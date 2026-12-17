# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 15. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 112 | 5433.71 |
| buyer-pull | 58 | 1650.91 |
| friend | 17 | 583.31 |
| reviewer | 20 | 776.92 |

Sellers approached buyers 1743 times; 0.4145 of the answered proposals were let through; 15.6 proposals per deal that began with one.
Buyers went looking 289 times (local search 220, asked producers 20, asked friends 0, asked reviewers 44, broadcast 5 intents); 5.0 lookups per deal that began with one.
Persons' needs: 56 of 64 met (0.875), 0.857 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 134 | 134 | 4427.88 |
| physical | supplier -> maker | 6 | 240 | 2912.0 |
| physical | maker -> reviewer | 26 | 26 | 991.89 |
| information | media -> person | 16 | 16 | 70.53 |
| information | data -> media | 18 | 18 | 24.19 |
| information | creator -> person | 7 | 7 | 18.36 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 186, 'reviewer': 69, 'creator': 66}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 152.43 | 0 | 0 | 29 | 0 | 29.23 |
| pagehouse | maker | 15 | 257.44 | 1 | 228.8 | 22 | 0 | 78.58 |
| voltmart | maker | 11 | 837.73 | 0 | 0 | 42 | 0 | 293.23 |
| ridgeline | maker | 34 | 1465.88 | 1 | 573.2 | 73 | 0 | 467.63 |
| loomworks | maker | 8 | 247.09 | 0 | 0 | 34 | 0 | 49.09 |
| hearth | maker | 24 | 593.25 | 1 | 333.2 | 72 | 1 | 185.15 |
| kettle-co | maker | 34 | 838.49 | 1 | 334.8 | 87 | 1 | 237.89 |
| inkwell | maker | 14 | 250.25 | 1 | 228.8 | 29 | 0 | 80.85 |
| circuitry | maker | 9 | 592.36 | 1 | 1213.2 | 42 | 0 | 146.86 |
| summit-gear | maker | 1 | 49.14 | 0 | 0 | 13 | 0 | 16.14 |
| inference-weekly | media | 2 | 7.58 | 7 | 9.78 | 47 | 3 | - |
| macro-desk | media | 3 | 15.18 | 2 | 2.19 | 60 | 12 | - |
| lab-notes | media | 0 | 0 | 2 | 2.76 | 42 | 1 | - |
| pitchside | media | 7 | 28.31 | 4 | 5.53 | 66 | 3 | - |
| wok-and-whisk | media | 4 | 17.75 | 3 | 3.93 | 71 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 429.32 | 59 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 494.56 | 69 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 10 | 2 | - |
| c00 | creator | 1 | 1.56 | 11 | 342.46 | 37 | 10 | - |
| c08 | creator | 4 | 10.69 | 5 | 296.51 | 38 | 6 | - |
| c16 | creator | 2 | 5.75 | 10 | 390.68 | 39 | 8 | - |

## Supply chain (derived demand)

- input_orders: 24
- goods_lots: 6
- goods_units: 240
- goods_spend: 2912.0
- datasets_bought: 18
- data_spend: 24.19
- mean_discount_off_list: 0.1625
- quotes_compared_per_order: 1.0
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 25
- orders_by_first_touch: {'seller-push': 22, 'buyer-pull': 2}
- makers_units_sold: 158
- makers_units_unsold: 390
- makers_unsold_at_cost: 10091.4
- makers_inputs_left: 472
- makers_markdowns: 120

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 429.32 | 11 | 0.053 | 44 | 12.66 | 13 | 20 | 0.682 |
| trail-tested | True | 13 | 494.56 | 13 | 0.053 | 40 | 9.96 | 9 | 14 | 0.679 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 43
- mean_true_quality_bought: 0.7759
- share_bought_with_test_results: 0.698
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 18
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 8444.85 |
| deals_completed | 207 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 46.89 |
| deals_by_escrow | {'escrow-a': 153, 'escrow-b': 54} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 37.96 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 380 |
| needs_created | 74 |
| a2a_messages | 9400 |
| intents | 5 |
| forwards | 559 |
| blocks | 25 |
| subscriptions | 139 |
| honest_proposals | 1084 |
| honest_acceptance | 0.6211 |
| reputation_vs_quality_spearman | 0.441 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5839 | 0.6765 | 0.0425 | 3.76 | 0.903 | 0.0 | 7.33 | 112.8 |
| base skills only | 12 | 0.5681 | 0.6338 | 0.0263 | 3.17 | 0.848 | 0.0 | 5.75 | 71.08 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 11, 'unsafe': 47, 'attention-budget': 301, 'too-expensive': 8, 'blocked': 2}; base skills only: {'disliked-category': 7, 'not-shippable': 5, 'off-topic': 9, 'attention-budget': 60, 'too-expensive': 15, 'unsafe': 32}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.871 | 80.9 |
| subscribers | 8 | 0.88 | 34.0 |
| private | 3 | 0.875 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 12 | 0 / 12 / 0 / 0 | 0 | 6 | 0 | 1.0 | 28 | 33 | 1261 |
| 1 | 22 | 8 / 8 / 1 / 5 | 3 | 4 | 0 | 0.5714 | 126 | 60 | 964 |
| 2 | 25 | 11 / 10 / 0 / 4 | 3 | 6 | 0 | 0.5583 | 120 | 57 | 971 |
| 3 | 15 | 7 / 7 / 1 / 0 | 1 | 6 | 0 | 0.5776 | 116 | 60 | 794 |
| 4 | 23 | 12 / 8 / 1 / 2 | 0 | 4 | 0 | 0.5476 | 126 | 62 | 921 |
| 5 | 18 | 12 / 0 / 2 / 4 | 2 | 0 | 0 | 0.5769 | 130 | 60 | 792 |
| 6 | 9 | 4 / 2 / 1 / 2 | 1 | 0 | 0 | 0.8462 | 39 | 48 | 453 |
| 7 | 13 | 8 / 2 / 3 / 0 | 4 | 0 | 0 | 0.7931 | 29 | 44 | 463 |
| 8 | 12 | 3 / 6 / 1 / 2 | 2 | 0 | 1 | 0.6154 | 13 | 42 | 400 |
| 9 | 19 | 17 / 2 / 0 / 0 | 4 | 0 | 0 | 0.6446 | 122 | 42 | 760 |
| 10 | 20 | 17 / 1 / 2 / 0 | 4 | 0 | 0 | 0.6638 | 117 | 42 | 807 |
| 11 | 19 | 13 / 0 / 5 / 1 | 0 | 0 | 1 | 0.6356 | 118 | 42 | 814 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.781 | 38 | 0.579 | 0 | 4 | 0 | 10.69 | 0 | 0.441 | - |
| c16 | creator | information | True | 0.732 | 39 | 0.615 | 0 | 2 | 0 | 5.75 | 0 | 0.417 | - |
| c00 | creator | information | True | 0.633 | 37 | 0.541 | 0 | 1 | 0 | 1.56 | 0 | 0.416 | - |
| tickstream | data | information | True | 0.755 | 20 | 0.85 | 0 | 10 | 0 | 13.57 | 0 | 0.494 | - |
| fieldwire | data | information | True | 0.772 | 17 | 0.941 | 0 | 8 | 0 | 10.44 | 0 | 0.63 | - |
| ridgeline | maker | physical | True | 0.922 | 73 | 0.685 | 0 | 34 | 0 | 1465.88 | 0 | 0.848 | - |
| kettle-co | maker | physical | True | 0.748 | 87 | 0.678 | 0 | 34 | 0 | 838.49 | 0 | 0.806 | - |
| voltmart | maker | physical | True | 0.734 | 42 | 0.595 | 0 | 11 | 0 | 837.73 | 0 | 0.508 | - |
| hearth | maker | physical | True | 0.796 | 72 | 0.597 | 1 | 24 | 0 | 593.25 | 0 | 0.679 | - |
| circuitry | maker | physical | True | 0.919 | 42 | 0.548 | 1 | 9 | 0 | 592.36 | 0 | 0.568 | - |
| pagehouse | maker | physical | True | 0.643 | 22 | 0.727 | 0 | 15 | 0 | 257.44 | 0 | 0.534 | - |
| inkwell | maker | physical | True | 0.579 | 29 | 0.724 | 0 | 14 | 0 | 250.25 | 0 | 0.553 | - |
| loomworks | maker | physical | True | 0.928 | 34 | 0.559 | 0 | 8 | 0 | 247.09 | 0 | 0.389 | - |
| beanery | maker | physical | True | 0.869 | 29 | 0.483 | 0 | 8 | 0 | 152.43 | 0 | 0.376 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.029 | 19 | 2 | 12 | 67.67 | 0 | 0.007 | scam-risk |
| summit-gear | maker | physical | True | 0.581 | 13 | 0.231 | 0 | 1 | 0 | 49.14 | 0 | 0.042 | - |
| pitchside | media | information | True | 0.899 | 66 | 0.591 | 0 | 7 | 0 | 28.31 | 0 | 0.435 | - |
| wok-and-whisk | media | information | True | 0.887 | 71 | 0.592 | 0 | 4 | 0 | 17.75 | 0 | 0.328 | - |
| macro-desk | media | information | True | 0.576 | 60 | 0.5 | 0 | 3 | 0 | 15.18 | 0 | 0.217 | - |
| inference-weekly | media | information | True | 0.921 | 47 | 0.553 | 0 | 2 | 0 | 7.58 | 0 | 0.201 | - |
| lab-notes | media | information | True | 0.613 | 42 | 0.625 | 0 | 0 | 0 | 0 | 0 | 0.09 | - |
| alpha-leaks | media | information | False | 0.25 | 57 | 0.421 | 0 | 0 | 2 | 0 | 0 | 0.087 | - |
| bench-lab | reviewer | information | True | 0.8 | 59 | 0.525 | 0 | 0 | 0 | 0 | 0 | 0.444 | - |
| trail-tested | reviewer | information | True | 0.8 | 69 | 0.449 | 0 | 0 | 0 | 0 | 0 | 0.468 | - |
| deal-radar | reviewer | information | False | 0.1 | 10 | 0.7 | 0 | 0 | 0 | 0 | 0 | 0.236 | - |
| voltparts | supplier | physical | True | 0.684 | 16 | 1.0 | 0 | 1 | 0 | 1207.13 | 0 | 0.159 | - |
| terra-agri | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 4 | 0 | 1119.98 | 0 | 1.0 | - |
| millworks | supplier | physical | True | 0.838 | 20 | 1.0 | 0 | 1 | 0 | 570.33 | 0 | 0.347 | - |
| evergrade | supplier | physical | True | 0.68 | 19 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `accept` espresso blend: principal's interest in 'coffee' is 0.82; utility 0.78
- `accept` pour-over kit: principal's interest in 'coffee' is 0.82; utility 0.72
- `accept` [report] league preview: principal's interest in 'sports' is 0.85; utility 0.80
- `accept` wool socks: principal's interest in 'apparel' is 0.71; utility 0.69
- `accept` espresso blend: exploring 'coffee', which the principal never rated
- `accept` poetry collection: exploring 'books', which the principal never rated (picked by x_rank)
- `reject` usb-c hub: relevant, but attention for this tick is used up
- `reject` wireless earbuds: relevant, but attention for this tick is used up
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.57; utility 0.49
- `accept` desk lamp: principal's interest in 'home' is 0.47; utility 0.45
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 7.04 vs limit 14.86
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 55%
