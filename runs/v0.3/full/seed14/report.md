# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 14. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 100 | 5891.62 |
| buyer-pull | 46 | 1568.65 |
| friend | 24 | 544.28 |
| reviewer | 12 | 344.56 |

Sellers approached buyers 1667 times; 0.3952 of the answered proposals were let through; 16.7 proposals per deal that began with one.
Buyers went looking 264 times (local search 198, asked producers 27, asked friends 0, asked reviewers 33, broadcast 6 intents); 5.7 lookups per deal that began with one.
Persons' needs: 53 of 54 met (0.981), 0.755 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 97 | 97 | 3903.58 |
| physical | supplier -> maker | 5 | 200 | 3426.4 |
| physical | maker -> reviewer | 24 | 24 | 864.79 |
| information | media -> person | 25 | 25 | 106.76 |
| information | creator -> person | 15 | 15 | 27.64 |
| information | data -> media | 16 | 16 | 19.94 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 30, 'media': 154, 'reviewer': 67, 'creator': 80}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 13 | 283.71 | 1 | 268.8 | 51 | 1 | 83.51 |
| pagehouse | maker | 9 | 143.73 | 0 | 0 | 32 | 0 | 34.83 |
| voltmart | maker | 7 | 491.61 | 1 | 1027.6 | 17 | 0 | 145.11 |
| ridgeline | maker | 26 | 1088.4 | 1 | 580 | 61 | 1 | 321.15 |
| loomworks | maker | 4 | 146.37 | 1 | 430.8 | 1 | 1 | 47.37 |
| hearth | maker | 23 | 579.12 | 0 | 0 | 47 | 0 | 163.32 |
| kettle-co | maker | 2 | 55.14 | 0 | 0 | 23 | 0 | 20.49 |
| inkwell | maker | 6 | 108.15 | 0 | 0 | 36 | 0 | 35.55 |
| circuitry | maker | 20 | 1364.72 | 1 | 1119.2 | 68 | 0 | 373.74 |
| summit-gear | maker | 9 | 379.71 | 0 | 0 | 37 | 0 | 82.71 |
| inference-weekly | media | 5 | 19.25 | 4 | 5.52 | 73 | 1 | - |
| macro-desk | media | 2 | 6.8 | 4 | 4.69 | 13 | 2 | - |
| lab-notes | media | 4 | 21.33 | 3 | 3.9 | 86 | 2 | - |
| pitchside | media | 5 | 24.31 | 2 | 2.45 | 38 | 11 | - |
| wok-and-whisk | media | 9 | 30.74 | 3 | 3.38 | 51 | 19 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 477.65 | 78 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 319.13 | 44 | 30 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 9 | 12.81 | 3 | 89.05 | 69 | 2 | - |
| c08 | creator | 3 | 8.0 | 9 | 167.74 | 26 | 7 | - |
| c16 | creator | 3 | 6.05 | 9 | 169.71 | 34 | 2 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 5
- goods_units: 200
- goods_spend: 3426.4
- datasets_bought: 16
- data_spend: 19.94
- mean_discount_off_list: 0.169
- quotes_compared_per_order: 1.6
- production_blocked: 3
- shortages_reported: 3
- input_needs_opened: 23
- orders_by_first_touch: {'seller-push': 20, 'buyer-pull': 1}
- makers_units_sold: 119
- makers_units_unsold: 450
- makers_unsold_at_cost: 12642.42
- makers_inputs_left: 411
- makers_markdowns: 148

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 477.65 | 13 | 0.028 | 33 | 12.17 | 12 | 18 | 0.609 |
| trail-tested | True | 9 | 319.13 | 9 | 0.042 | 30 | 2.35 | 4 | 14 | 0.577 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.096 |

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.7681
- share_bought_with_test_results: 0.697
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 15
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 8349.11 |
| deals_completed | 182 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 46.62 |
| deals_by_escrow | {'escrow-a': 123, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 35.82 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 410 |
| needs_created | 65 |
| a2a_messages | 8723 |
| intents | 6 |
| forwards | 476 |
| blocks | 21 |
| subscriptions | 115 |
| honest_proposals | 1005 |
| honest_acceptance | 0.6176 |
| reputation_vs_quality_spearman | 0.719 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5137 | 0.6385 | 0.0362 | 3.46 | 0.967 | 0.0 | 7.33 | 92.2 |
| base skills only | 12 | 0.505 | 0.6096 | 0.0214 | 2.6 | 1.0 | 0.0 | 4.08 | 59.41 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 32, 'attention-budget': 251, 'disliked-category': 1, 'too-expensive': 18, 'unsafe': 75}; base skills only: {'off-topic': 13, 'disliked-category': 7, 'attention-budget': 80, 'too-expensive': 17, 'not-shippable': 6, 'unsafe': 12}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.874 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.969 | 78.9 |
| subscribers | 8 | 1.0 | 27.1 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 4 | 0 | 0.875 | 24 | 36 | 1159 |
| 1 | 17 | 10 / 7 / 0 / 0 | 3 | 4 | 0 | 0.6796 | 104 | 60 | 838 |
| 2 | 29 | 13 / 12 / 4 / 0 | 3 | 6 | 0 | 0.6129 | 124 | 61 | 993 |
| 3 | 26 | 11 / 10 / 3 / 2 | 1 | 6 | 0 | 0.5794 | 126 | 60 | 953 |
| 4 | 25 | 15 / 5 / 3 / 2 | 3 | 4 | 0 | 0.5887 | 126 | 60 | 961 |
| 5 | 13 | 9 / 0 / 3 / 1 | 3 | 0 | 0 | 0.561 | 124 | 62 | 713 |
| 6 | 9 | 5 / 1 / 2 / 1 | 2 | 0 | 0 | 0.7917 | 24 | 42 | 393 |
| 7 | 4 | 2 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5833 | 12 | 42 | 255 |
| 8 | 6 | 2 / 2 / 1 / 1 | 1 | 0 | 0 | 0.6923 | 13 | 43 | 296 |
| 9 | 18 | 13 / 0 / 0 / 5 | 2 | 0 | 1 | 0.6034 | 117 | 42 | 719 |
| 10 | 15 | 11 / 2 / 2 / 0 | 0 | 0 | 0 | 0.6182 | 110 | 42 | 719 |
| 11 | 15 | 9 / 0 / 6 / 0 | 1 | 0 | 1 | 0.62 | 101 | 42 | 724 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.703 | 69 | 0.435 | 0 | 9 | 0 | 12.81 | 0 | 0.452 | - |
| c08 | creator | information | True | 0.721 | 26 | 0.846 | 0 | 3 | 0 | 8.0 | 0 | 0.436 | - |
| c16 | creator | information | True | 0.507 | 34 | 0.824 | 0 | 3 | 0 | 6.05 | 0 | 0.364 | - |
| tickstream | data | information | True | 0.761 | 20 | 0.8 | 0 | 9 | 0 | 11.54 | 0 | 0.703 | - |
| fieldwire | data | information | True | 0.815 | 18 | 0.824 | 0 | 7 | 0 | 8.24 | 0 | 0.725 | - |
| circuitry | maker | physical | True | 0.597 | 68 | 0.75 | 0 | 20 | 0 | 1364.72 | 0 | 0.897 | - |
| ridgeline | maker | physical | True | 0.941 | 61 | 0.59 | 0 | 26 | 0 | 1088.4 | 0 | 0.978 | - |
| hearth | maker | physical | True | 0.805 | 47 | 0.66 | 0 | 23 | 0 | 579.12 | 0 | 0.776 | - |
| voltmart | maker | physical | True | 0.788 | 17 | 0.688 | 0 | 7 | 0 | 491.61 | 0 | 0.711 | - |
| summit-gear | maker | physical | True | 0.76 | 37 | 0.611 | 0 | 9 | 0 | 379.71 | 0 | 0.541 | - |
| beanery | maker | physical | True | 0.872 | 51 | 0.765 | 0 | 13 | 0 | 283.71 | 0 | 0.765 | - |
| loomworks | maker | physical | True | 0.899 | 1 | 0.0 | 0 | 4 | 0 | 146.37 | 0 | 0.602 | - |
| pagehouse | maker | physical | True | 0.816 | 32 | 0.469 | 0 | 9 | 0 | 143.73 | 0 | 0.52 | - |
| inkwell | maker | physical | True | 0.591 | 36 | 0.571 | 0 | 6 | 0 | 108.15 | 0 | 0.246 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 23 | 2 | 11 | 67.67 | 0 | 0.009 | scam-risk |
| kettle-co | maker | physical | True | 0.658 | 23 | 0.182 | 1 | 2 | 0 | 55.14 | 0 | 0.082 | - |
| wok-and-whisk | media | information | True | 0.567 | 51 | 0.686 | 0 | 9 | 0 | 30.74 | 0 | 0.477 | - |
| pitchside | media | information | True | 0.926 | 38 | 0.526 | 0 | 5 | 0 | 24.31 | 0 | 0.395 | - |
| lab-notes | media | information | True | 0.558 | 86 | 0.558 | 1 | 4 | 0 | 21.33 | 0 | 0.263 | - |
| inference-weekly | media | information | True | 0.746 | 73 | 0.417 | 0 | 5 | 0 | 19.25 | 0 | 0.475 | - |
| macro-desk | media | information | True | 0.558 | 13 | 0.308 | 0 | 2 | 0 | 6.8 | 0 | 0.182 | - |
| alpha-leaks | media | information | False | 0.25 | 61 | 0.279 | 2 | 0 | 0 | 0 | 0 | 0.012 | - |
| bench-lab | reviewer | information | True | 0.8 | 78 | 0.474 | 0 | 0 | 0 | 0 | 0 | 0.555 | - |
| trail-tested | reviewer | information | True | 0.8 | 44 | 0.545 | 0 | 0 | 0 | 0 | 0 | 0.474 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.253 | - |
| evergrade | supplier | physical | True | 0.725 | 22 | 1.0 | 0 | 3 | 0 | 2119.35 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.739 | 20 | 1.0 | 0 | 1 | 0 | 1022.46 | 0 | 0.57 | - |
| terra-agri | supplier | physical | True | 0.929 | 24 | 0.917 | 0 | 1 | 0 | 267.46 | 0 | 0.756 | - |
| millworks | supplier | physical | True | 0.83 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` Premium mechanical keyboard: flagged by a subscribed labeler / safety rules
- `accept` transfer rumours: principal's interest in 'sports' is 0.77; utility 0.72; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` FX weekly: principal's interest in 'markets' is 0.80; utility 0.69; recommended by a friend
- `accept` fusion progress recap: principal's interest in 'science' is 0.55; utility 0.48
- `accept` [test] ultralight tent: exploring 'outdoor', which the principal never rated
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` [report] league preview: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` ceramic mug set: principal's interest in 'home' is 0.83; utility 0.85; recommended by a friend
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.89; utility 0.81; recommended by a friend
- `accept` [test] merino t-shirt: principal's interest in 'apparel' is 0.57; utility 0.46
- `produce` coffee: 5 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 59%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.62, list 7.91 vs limit 19.97; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 59%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 31.62 vs limit 66.93
