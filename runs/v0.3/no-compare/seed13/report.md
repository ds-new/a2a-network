# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 13. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 104 | 3091.97 |
| buyer-pull | 36 | 1266.39 |
| friend | 21 | 437.79 |
| reviewer | 17 | 528.46 |

Sellers approached buyers 1607 times; 0.4308 of the answered proposals were let through; 15.5 proposals per deal that began with one.
Buyers went looking 208 times (local search 160, asked producers 14, asked friends 0, asked reviewers 30, broadcast 4 intents); 5.8 lookups per deal that began with one.
Persons' needs: 47 of 49 met (0.959), 0.894 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 120 | 120 | 3347.42 |
| physical | maker -> reviewer | 24 | 24 | 957.84 |
| physical | supplier -> maker | 3 | 120 | 932.8 |
| information | media -> person | 11 | 11 | 54.33 |
| information | data -> media | 14 | 14 | 17.48 |
| information | creator -> person | 6 | 6 | 14.74 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 34, 'media': 145, 'reviewer': 77, 'creator': 51}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 33 | 696.8 | 1 | 272.8 | 88 | 1 | 201.24 |
| pagehouse | maker | 9 | 150.89 | 0 | 0 | 30 | 0 | 41.99 |
| voltmart | maker | 3 | 251.72 | 0 | 0 | 17 | 0 | 103.22 |
| ridgeline | maker | 21 | 818.57 | 0 | 0 | 55 | 0 | 249.32 |
| loomworks | maker | 11 | 453.86 | 1 | 433.6 | 38 | 1 | 192.25 |
| hearth | maker | 8 | 187.34 | 0 | 0 | 22 | 0 | 60.29 |
| kettle-co | maker | 29 | 713.22 | 0 | 0 | 87 | 0 | 208.87 |
| inkwell | maker | 18 | 312.14 | 1 | 226.4 | 46 | 1 | 94.34 |
| circuitry | maker | 5 | 352.97 | 0 | 0 | 18 | 0 | 105.47 |
| summit-gear | maker | 5 | 238.99 | 0 | 0 | 14 | 0 | 73.99 |
| inference-weekly | media | 0 | 0 | 1 | 1.34 | 42 | 0 | - |
| macro-desk | media | 4 | 21.61 | 3 | 3.51 | 34 | 3 | - |
| lab-notes | media | 1 | 4.78 | 4 | 5.19 | 31 | 2 | - |
| pitchside | media | 1 | 2.9 | 2 | 2.36 | 38 | 1 | - |
| wok-and-whisk | media | 5 | 22.88 | 4 | 5.08 | 95 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 443.43 | 56 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 446.4 | 73 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 1 | 2.84 | 6 | 119.11 | 27 | 5 | - |
| c08 | creator | 2 | 5.84 | 8 | 181.4 | 25 | 7 | - |
| c16 | creator | 3 | 5.79 | 6 | 188.27 | 25 | 2 | - |

## Supply chain (derived demand)

- input_orders: 17
- goods_lots: 3
- goods_units: 120
- goods_spend: 932.8
- datasets_bought: 14
- data_spend: 17.48
- mean_discount_off_list: 0.1711
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 17
- orders_by_first_touch: {'seller-push': 17}
- makers_units_sold: 142
- makers_units_unsold: 393
- makers_unsold_at_cost: 9524.13
- makers_inputs_left: 365
- makers_markdowns: 111

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 443.43 | 11 | 0.036 | 29 | 3.02 | 4 | 17 | 0.613 |
| trail-tested | True | 11 | 446.4 | 11 | 0.044 | 30 | 18.29 | 15 | 14 | 0.628 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.7942
- share_bought_with_test_results: 0.833
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 15
- evidence_requests: 30

## Totals

| metric | value |
|---|---|
| gmv | 5324.61 |
| deals_completed | 178 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 29.64 |
| deals_by_escrow | {'escrow-a': 141, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 38.68 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 371 |
| needs_created | 54 |
| a2a_messages | 8445 |
| intents | 4 |
| forwards | 515 |
| blocks | 23 |
| subscriptions | 130 |
| honest_proposals | 979 |
| honest_acceptance | 0.6813 |
| reputation_vs_quality_spearman | 0.479 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5777 | 0.7016 | 0.0237 | 3.51 | 0.958 | 0.0 | 7.08 | 72.47 |
| base skills only | 12 | 0.5461 | 0.654 | 0.0253 | 2.75 | 0.96 | 0.0 | 4.33 | 42.22 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 17, 'attention-budget': 181, 'too-expensive': 21, 'unsafe': 95}; base skills only: {'off-topic': 10, 'disliked-category': 2, 'too-expensive': 11, 'attention-budget': 40, 'not-shippable': 16, 'unsafe': 30}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.902 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.926 | 69.5 |
| subscribers | 8 | 1.0 | 35.2 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 | 0 | 6 | 0 | 1.0 | 16 | 36 | 1161 |
| 1 | 17 | 8 / 8 / 0 / 1 | 2 | 4 | 0 | 0.6393 | 122 | 48 | 832 |
| 2 | 23 | 12 / 8 / 3 / 0 | 2 | 6 | 0 | 0.5849 | 106 | 51 | 882 |
| 3 | 24 | 10 / 7 / 4 / 3 | 2 | 6 | 0 | 0.6106 | 113 | 58 | 879 |
| 4 | 18 | 11 / 2 / 3 / 2 | 3 | 2 | 0 | 0.626 | 123 | 61 | 822 |
| 5 | 18 | 15 / 0 / 1 / 2 | 0 | 0 | 0 | 0.6667 | 114 | 61 | 811 |
| 6 | 12 | 8 / 1 / 2 / 1 | 4 | 0 | 0 | 0.7742 | 31 | 57 | 448 |
| 7 | 6 | 1 / 2 / 2 / 1 | 0 | 0 | 0 | 0.8333 | 24 | 41 | 358 |
| 8 | 9 | 2 / 1 / 2 / 4 | 0 | 0 | 0 | 0.6154 | 13 | 51 | 341 |
| 9 | 14 | 11 / 0 / 1 / 2 | 0 | 0 | 0 | 0.7105 | 114 | 42 | 652 |
| 10 | 11 | 10 / 0 / 1 / 0 | 1 | 0 | 0 | 0.7255 | 102 | 42 | 555 |
| 11 | 19 | 15 / 1 / 2 / 1 | 3 | 0 | 0 | 0.8119 | 101 | 42 | 704 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.563 | 25 | 0.48 | 0 | 2 | 0 | 5.84 | 0 | 0.368 | - |
| c16 | creator | information | True | 0.521 | 25 | 0.68 | 0 | 3 | 0 | 5.79 | 0 | 0.399 | - |
| c00 | creator | information | True | 0.823 | 27 | 0.815 | 0 | 1 | 0 | 2.84 | 0 | 0.45 | - |
| fieldwire | data | information | True | 0.904 | 15 | 1.0 | 0 | 9 | 0 | 11.13 | 0 | 0.679 | - |
| tickstream | data | information | True | 0.65 | 19 | 1.0 | 0 | 5 | 0 | 6.21 | 0 | 0.399 | - |
| ridgeline | maker | physical | True | 0.722 | 55 | 0.745 | 0 | 21 | 0 | 818.57 | 0 | 0.663 | - |
| kettle-co | maker | physical | True | 0.759 | 87 | 0.667 | 0 | 29 | 0 | 713.22 | 0 | 0.88 | - |
| beanery | maker | physical | True | 0.66 | 88 | 0.591 | 0 | 33 | 0 | 696.8 | 0 | 0.84 | - |
| loomworks | maker | physical | True | 0.878 | 38 | 0.895 | 0 | 11 | 0 | 453.86 | 0 | 0.648 | - |
| circuitry | maker | physical | True | 0.644 | 18 | 0.278 | 0 | 5 | 0 | 352.97 | 0 | 0.486 | - |
| inkwell | maker | physical | True | 0.906 | 46 | 0.804 | 0 | 18 | 0 | 312.14 | 0 | 0.761 | - |
| voltmart | maker | physical | True | 0.644 | 17 | 0.235 | 1 | 3 | 0 | 251.72 | 0 | 0.253 | - |
| summit-gear | maker | physical | True | 0.722 | 14 | 1.0 | 0 | 5 | 0 | 238.99 | 0 | 0.367 | - |
| hearth | maker | physical | True | 0.726 | 22 | 0.955 | 0 | 8 | 0 | 187.34 | 0 | 0.371 | - |
| pagehouse | maker | physical | True | 0.93 | 30 | 0.733 | 0 | 9 | 0 | 150.89 | 0 | 0.476 | - |
| brandz-outlet | maker | physical | False | 0.05 | 590 | 0.024 | 21 | 2 | 9 | 67.67 | 0 | 0.012 | scam-risk |
| wok-and-whisk | media | information | True | 0.623 | 95 | 0.6 | 0 | 5 | 0 | 22.88 | 0 | 0.378 | - |
| macro-desk | media | information | True | 0.758 | 34 | 0.676 | 0 | 4 | 0 | 21.61 | 0 | 0.422 | - |
| lab-notes | media | information | True | 0.839 | 31 | 0.548 | 0 | 1 | 0 | 4.78 | 0 | 0.192 | - |
| pitchside | media | information | True | 0.782 | 38 | 0.5 | 0 | 1 | 0 | 2.9 | 0 | 0.223 | - |
| inference-weekly | media | information | True | 0.631 | 42 | 0.595 | 0 | 0 | 0 | 0 | 0 | 0.19 | - |
| alpha-leaks | media | information | False | 0.25 | 29 | 0.138 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 56 | 0.589 | 0 | 0 | 0 | 0 | 0 | 0.548 | - |
| trail-tested | reviewer | information | True | 0.8 | 73 | 0.521 | 0 | 0 | 0 | 0 | 0 | 0.552 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.263 | - |
| terra-agri | supplier | physical | True | 0.897 | 29 | 1.0 | 0 | 2 | 0 | 496.71 | 0 | 1.0 | - |
| millworks | supplier | physical | True | 0.679 | 16 | 1.0 | 0 | 1 | 0 | 431.43 | 0 | 0.647 | - |
| voltparts | supplier | physical | True | 0.786 | 16 | 0.938 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.813 | 23 | 0.957 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` ceramic mug set: principal's interest in 'home' is 0.43; utility 0.43; recommended by a friend
- `accept` linen sheets: principal's interest in 'home' is 0.43; utility 0.41
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` training science: principal's interest in 'sports' is 0.60; utility 0.51; recommended by a friend
- `accept` wool socks: principal's interest in 'apparel' is 0.57; utility 0.49
- `reject` [test] economics primer: relevant, but attention for this tick is used up
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.75; utility 0.64
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.75; utility 0.60
- `accept` usb-c hub: principal's interest in 'electronics' is 0.67; utility 0.60
- `accept` espresso blend: principal's interest in 'coffee' is 0.70; utility 0.66
- `accept` [test] headlamp: principal's interest in 'outdoor' is 0.60; utility 0.49
- `accept` linen sheets: principal's interest in 'home' is 0.41; utility 0.40
- `produce` coffee: 13 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 55%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.75, list 8.16 vs limit 17.75
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 60%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
