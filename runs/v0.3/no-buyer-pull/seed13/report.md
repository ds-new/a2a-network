# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 13. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 110 | 3011.06 |
| buyer-pull | 0 | 0 |
| friend | 27 | 669.67 |
| reviewer | 0 | 0 |

Sellers approached buyers 1457 times; 0.4727 of the answered proposals were let through; 13.2 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 31 of 56 met (0.554), 0.323 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 107 | 107 | 2958.18 |
| physical | supplier -> maker | 2 | 80 | 652.8 |
| information | media -> person | 7 | 7 | 29.74 |
| information | creator -> person | 9 | 9 | 24.81 |
| information | data -> media | 12 | 12 | 15.2 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 152, 'reviewer': 0, 'creator': 62}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 22 | 468.1 | 1 | 326.4 | 98 | 0 | 129.54 |
| pagehouse | maker | 7 | 113.71 | 0 | 0 | 24 | 0 | 29.01 |
| voltmart | maker | 0 | 0 | 0 | 0 | 16 | 0 | 0 |
| ridgeline | maker | 7 | 235.93 | 0 | 0 | 62 | 0 | 62.68 |
| loomworks | maker | 12 | 458.07 | 0 | 0 | 40 | 0 | 161.07 |
| hearth | maker | 4 | 99.93 | 0 | 0 | 17 | 0 | 34.48 |
| kettle-co | maker | 29 | 663.36 | 1 | 326.4 | 78 | 0 | 189.81 |
| inkwell | maker | 14 | 241.54 | 0 | 0 | 46 | 0 | 72.14 |
| circuitry | maker | 6 | 370.28 | 0 | 0 | 22 | 0 | 73.28 |
| summit-gear | maker | 6 | 265.26 | 0 | 0 | 16 | 0 | 67.26 |
| inference-weekly | media | 0 | 0 | 2 | 2.65 | 32 | 0 | - |
| macro-desk | media | 0 | 0 | 0 | 0 | 22 | 0 | - |
| lab-notes | media | 2 | 10.04 | 6 | 7.93 | 47 | 0 | - |
| pitchside | media | 2 | 6.44 | 1 | 1.04 | 36 | 0 | - |
| wok-and-whisk | media | 3 | 12.02 | 3 | 3.58 | 73 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 0 | 0 | 4 | 79.88 | 18 | 0 | - |
| c08 | creator | 7 | 20.14 | 5 | 148.78 | 43 | 0 | - |
| c16 | creator | 2 | 4.06 | 5 | 196.81 | 25 | 0 | - |

## Supply chain (derived demand)

- input_orders: 14
- goods_lots: 2
- goods_units: 80
- goods_spend: 652.8
- datasets_bought: 12
- data_spend: 15.2
- mean_discount_off_list: 0.1873
- quotes_compared_per_order: 1.0
- production_blocked: 8
- shortages_reported: 8
- input_needs_opened: 17
- orders_by_first_touch: {'seller-push': 14}
- makers_units_sold: 107
- makers_units_unsold: 369
- makers_unsold_at_cost: 8994.09
- makers_inputs_left: 384
- makers_markdowns: 102

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 17 | 0.454 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 14 | 0.392 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 17
- mean_true_quality_bought: 0.7378
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 3680.73 |
| deals_completed | 137 |
| deals_refunded | 5 |
| platform_fee | 0.0 |
| escrow_fees | 20.9 |
| deals_by_escrow | {'escrow-a': 104, 'escrow-b': 33} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 26.33 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 325 |
| needs_created | 66 |
| a2a_messages | 7278 |
| intents | 0 |
| forwards | 395 |
| blocks | 21 |
| subscriptions | 100 |
| honest_proposals | 835 |
| honest_acceptance | 0.7886 |
| reputation_vs_quality_spearman | 0.328 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5816 | 0.7077 | 0.0209 | 2.99 | 0.724 | 4.0 | 5.75 | 68.13 |
| base skills only | 12 | 0.5799 | 0.6619 | 0.0285 | 1.95 | 0.37 | 8.0 | 4.5 | 47.51 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 5, 'too-expensive': 23, 'attention-budget': 118, 'unsafe': 65, 'disliked-category': 2}; base skills only: {'off-topic': 10, 'disliked-category': 5, 'too-expensive': 2, 'attention-budget': 11, 'not-shippable': 11, 'unsafe': 30}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.899 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.625 | 62.5 |
| subscribers | 8 | 0.647 | 28.8 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 16 | 36 | 1061 |
| 1 | 10 | 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7788 | 105 | 48 | 610 |
| 2 | 17 | 13 / 0 / 4 / 0 | 1 | 0 | 0 | 0.7816 | 88 | 46 | 686 |
| 3 | 12 | 8 / 0 / 4 / 0 | 1 | 0 | 0 | 0.759 | 83 | 60 | 599 |
| 4 | 18 | 15 / 0 / 3 / 0 | 2 | 0 | 0 | 0.7957 | 94 | 60 | 752 |
| 5 | 18 | 14 / 0 / 4 / 0 | 0 | 0 | 0 | 0.7444 | 92 | 60 | 732 |
| 6 | 3 | 1 / 0 / 2 / 0 | 0 | 0 | 1 | 0.8261 | 23 | 59 | 294 |
| 7 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 0.875 | 24 | 51 | 240 |
| 8 | 2 | 1 / 0 / 1 / 0 | 0 | 0 | 3 | 0.8889 | 9 | 42 | 204 |
| 9 | 25 | 23 / 0 / 2 / 0 | 5 | 0 | 2 | 0.8155 | 104 | 42 | 826 |
| 10 | 17 | 11 / 0 / 6 / 0 | 1 | 0 | 0 | 0.7404 | 105 | 42 | 663 |
| 11 | 13 | 12 / 0 / 1 / 0 | 2 | 0 | 2 | 0.8152 | 92 | 42 | 611 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.563 | 43 | 0.558 | 0 | 7 | 0 | 20.14 | 0 | 0.431 | - |
| c16 | creator | information | True | 0.521 | 25 | 0.88 | 0 | 2 | 0 | 4.06 | 0 | 0.415 | - |
| c00 | creator | information | True | 0.823 | 18 | 0.889 | 0 | 0 | 0 | 0 | 0 | 0.308 | - |
| tickstream | data | information | True | 0.65 | 19 | 1.0 | 0 | 7 | 0 | 8.72 | 0 | 0.522 | - |
| fieldwire | data | information | True | 0.904 | 17 | 1.0 | 0 | 5 | 0 | 6.36 | 0 | 0.423 | - |
| kettle-co | maker | physical | True | 0.759 | 78 | 0.769 | 0 | 29 | 0 | 663.36 | 0 | 0.879 | - |
| beanery | maker | physical | True | 0.66 | 98 | 0.812 | 0 | 22 | 0 | 468.1 | 0 | 0.76 | - |
| loomworks | maker | physical | True | 0.878 | 40 | 0.872 | 0 | 12 | 0 | 458.07 | 0 | 0.521 | - |
| circuitry | maker | physical | True | 0.644 | 22 | 0.682 | 0 | 6 | 0 | 370.28 | 0 | 0.402 | - |
| summit-gear | maker | physical | True | 0.722 | 16 | 1.0 | 0 | 6 | 0 | 265.26 | 0 | 0.425 | - |
| inkwell | maker | physical | True | 0.906 | 46 | 0.913 | 0 | 14 | 0 | 241.54 | 0 | 0.618 | - |
| ridgeline | maker | physical | True | 0.722 | 62 | 0.852 | 0 | 7 | 0 | 235.93 | 0 | 0.51 | - |
| pagehouse | maker | physical | True | 0.93 | 24 | 0.913 | 0 | 7 | 0 | 113.71 | 0 | 0.262 | - |
| hearth | maker | physical | True | 0.726 | 17 | 0.941 | 0 | 4 | 0 | 99.93 | 0 | 0.273 | - |
| voltmart | maker | physical | True | 0.644 | 16 | 0.312 | 0 | 0 | 0 | 0 | 0 | 0.001 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.026 | 19 | 0 | 4 | 0 | 0 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.623 | 73 | 0.764 | 0 | 3 | 0 | 12.02 | 0 | 0.287 | - |
| lab-notes | media | information | True | 0.839 | 47 | 0.553 | 0 | 2 | 0 | 10.04 | 0 | 0.291 | - |
| pitchside | media | information | True | 0.782 | 36 | 0.556 | 1 | 2 | 0 | 6.44 | 0 | 0.248 | - |
| inference-weekly | media | information | True | 0.631 | 32 | 0.594 | 0 | 0 | 0 | 0 | 0 | 0.103 | - |
| macro-desk | media | information | True | 0.758 | 22 | 0.682 | 0 | 0 | 0 | 0 | 0 | 0.07 | - |
| alpha-leaks | media | information | False | 0.25 | 34 | 0.5 | 0 | 0 | 1 | 0 | 0 | 0.03 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.897 | 29 | 1.0 | 0 | 2 | 0 | 649.54 | 0 | 1.0 | - |
| millworks | supplier | physical | True | 0.679 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.786 | 16 | 0.938 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.813 | 23 | 0.957 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` sci-fi novel: principal's interest in 'books' is 0.82; utility 0.75
- `accept` espresso blend: principal's interest in 'coffee' is 0.73; utility 0.55
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` fusion progress recap: principal's interest in 'science' is 0.42; utility 0.40; recommended by a friend
- `accept` espresso blend: principal's interest in 'coffee' is 0.67; utility 0.45
- `accept` wool socks: principal's interest in 'apparel' is 0.65; utility 0.31
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.64; utility 0.50; x_rank position 3
- `reject` portable ssd: relevant, but attention for this tick is used up
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `buy` espresso blend: best match for need 'need espresso blend (coffee)': fit 1.00, trust 0.90, list 19.8 vs limit 37.11; also asking 1 other seller(s) for a price
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.70; utility 0.62
- `accept` espresso blend: principal's interest in 'coffee' is 0.78; utility 0.74
- `produce` coffee: 14 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 76%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.67, list 10.04 vs limit 18.49
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
