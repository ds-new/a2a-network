# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 100 | 5779.27 |
| buyer-pull | 42 | 1138.66 |
| friend | 17 | 475.88 |
| reviewer | 14 | 538.68 |

Sellers approached buyers 1645 times; 0.4295 of the answered proposals were let through; 16.4 proposals per deal that began with one.
Buyers went looking 269 times (local search 209, asked producers 22, asked friends 0, asked reviewers 32, broadcast 6 intents); 6.4 lookups per deal that began with one.
Persons' needs: 59 of 62 met (0.952), 0.797 of those in the round they came up. 12 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 106 | 106 | 3760.1 |
| physical | supplier -> maker | 6 | 240 | 3200.8 |
| physical | maker -> reviewer | 24 | 24 | 878.95 |
| information | media -> person | 14 | 14 | 56.42 |
| information | creator -> person | 9 | 9 | 20.51 |
| information | data -> media | 14 | 14 | 15.71 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 163, 'reviewer': 77, 'creator': 79}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.88 | 0 | 0 | 7 | 0 | 11.08 |
| pagehouse | maker | 24 | 407.29 | 1 | 212.4 | 49 | 1 | 119.47 |
| voltmart | maker | 21 | 1477.18 | 1 | 933.2 | 53 | 0 | 445.02 |
| ridgeline | maker | 27 | 1036.35 | 1 | 450.8 | 81 | 1 | 285.6 |
| loomworks | maker | 4 | 142.29 | 1 | 450.8 | 22 | 1 | 43.29 |
| hearth | maker | 11 | 271.75 | 0 | 0 | 40 | 0 | 83.1 |
| kettle-co | maker | 7 | 177.62 | 0 | 0 | 39 | 0 | 54.42 |
| inkwell | maker | 19 | 333.35 | 1 | 210 | 41 | 1 | 103.45 |
| circuitry | maker | 1 | 70.6 | 1 | 943.6 | 1 | 0 | 21.1 |
| summit-gear | maker | 12 | 537.13 | 0 | 0 | 40 | 0 | 141.13 |
| inference-weekly | media | 0 | 0 | 3 | 3.34 | 40 | 1 | - |
| macro-desk | media | 3 | 14.8 | 3 | 3.32 | 51 | 9 | - |
| lab-notes | media | 0 | 0 | 4 | 4.26 | 50 | 4 | - |
| pitchside | media | 7 | 27.43 | 2 | 2.4 | 42 | 2 | - |
| wok-and-whisk | media | 4 | 13.49 | 2 | 2.39 | 84 | 11 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 478.36 | 69 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 332.58 | 52 | 37 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 10 | 2 | - |
| c00 | creator | 5 | 10.39 | 7 | 124.58 | 24 | 4 | - |
| c08 | creator | 3 | 7.84 | 3 | 69.98 | 63 | 7 | - |
| c16 | creator | 1 | 1.66 | 9 | 370.11 | 23 | 11 | - |

## Supply chain (derived demand)

- input_orders: 20
- goods_lots: 6
- goods_units: 240
- goods_spend: 3200.8
- datasets_bought: 14
- data_spend: 15.71
- mean_discount_off_list: 0.1721
- quotes_compared_per_order: 1.83
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 22
- orders_by_first_touch: {'buyer-pull': 1, 'seller-push': 19}
- makers_units_sold: 128
- makers_units_unsold: 458
- makers_unsold_at_cost: 11755.51
- makers_inputs_left: 434
- makers_markdowns: 140

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 478.36 | 13 | 0.024 | 32 | 17.73 | 12 | 20 | 0.71 |
| trail-tested | True | 9 | 332.58 | 9 | 0.04 | 31 | 10.99 | 5 | 17 | 0.643 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.7846
- share_bought_with_test_results: 0.742
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 15
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 7932.49 |
| deals_completed | 173 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 44.13 |
| deals_by_escrow | {'escrow-a': 116, 'escrow-b': 57} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 49.27 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 407 |
| needs_created | 74 |
| a2a_messages | 8460 |
| intents | 6 |
| forwards | 335 |
| blocks | 20 |
| subscriptions | 131 |
| honest_proposals | 987 |
| honest_acceptance | 0.682 |
| reputation_vs_quality_spearman | 0.612 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5439 | 0.6905 | 0.0309 | 3.59 | 0.939 | 0.0 | 5.17 | 65.23 |
| base skills only | 12 | 0.5539 | 0.6567 | 0.01 | 2.79 | 0.966 | 0.0 | 5.58 | 62.72 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 181, 'off-topic': 17, 'unsafe': 90, 'too-expensive': 20}; base skills only: {'off-topic': 6, 'disliked-category': 4, 'attention-budget': 69, 'too-expensive': 15, 'unsafe': 44, 'not-shippable': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.896 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.938 | 73.8 |
| subscribers | 8 | 1.0 | 33.2 |
| private | 3 | 0.875 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 3 | 0 | 0.963 | 27 | 36 | 1197 |
| 1 | 19 | 10 / 9 / 0 / 0 | 2 | 4 | 0 | 0.7264 | 106 | 52 | 827 |
| 2 | 18 | 5 / 8 / 4 / 1 | 2 | 6 | 0 | 0.6296 | 108 | 60 | 791 |
| 3 | 28 | 18 / 6 / 4 / 0 | 1 | 6 | 0 | 0.6897 | 116 | 61 | 925 |
| 4 | 23 | 14 / 7 / 1 / 1 | 3 | 5 | 0 | 0.64 | 125 | 61 | 872 |
| 5 | 21 | 18 / 0 / 2 / 1 | 2 | 0 | 0 | 0.6311 | 122 | 61 | 817 |
| 6 | 9 | 7 / 0 / 1 / 1 | 4 | 0 | 0 | 0.8276 | 29 | 50 | 426 |
| 7 | 6 | 2 / 2 / 1 / 1 | 2 | 0 | 0 | 0.7692 | 13 | 42 | 285 |
| 8 | 5 | 2 / 2 / 0 / 1 | 2 | 0 | 0 | 0.5 | 14 | 43 | 273 |
| 9 | 18 | 11 / 1 / 2 / 4 | 0 | 0 | 0 | 0.6818 | 113 | 42 | 752 |
| 10 | 11 | 6 / 2 / 1 / 2 | 1 | 0 | 0 | 0.6697 | 110 | 42 | 677 |
| 11 | 10 | 7 / 0 / 1 / 2 | 1 | 0 | 0 | 0.7059 | 104 | 42 | 618 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.666 | 24 | 0.667 | 0 | 5 | 0 | 10.39 | 0 | 0.38 | - |
| c08 | creator | information | True | 0.66 | 63 | 0.714 | 0 | 3 | 0 | 7.84 | 0 | 0.324 | - |
| c16 | creator | information | True | 0.541 | 23 | 0.783 | 0 | 1 | 0 | 1.66 | 0 | 0.447 | - |
| tickstream | data | information | True | 0.719 | 21 | 0.81 | 0 | 8 | 0 | 8.74 | 0 | 0.494 | - |
| fieldwire | data | information | True | 0.694 | 19 | 0.842 | 0 | 6 | 0 | 6.83 | 0 | 0.654 | - |
| voltmart | maker | physical | True | 0.778 | 53 | 0.736 | 0 | 21 | 0 | 1477.18 | 0 | 0.812 | - |
| ridgeline | maker | physical | True | 0.783 | 81 | 0.778 | 0 | 27 | 0 | 1036.35 | 0 | 0.75 | - |
| summit-gear | maker | physical | True | 0.746 | 40 | 0.789 | 0 | 12 | 0 | 537.13 | 0 | 0.588 | - |
| pagehouse | maker | physical | True | 0.893 | 49 | 0.875 | 0 | 24 | 0 | 407.29 | 0 | 0.755 | - |
| inkwell | maker | physical | True | 0.9 | 41 | 0.7 | 0 | 19 | 0 | 333.35 | 0 | 0.68 | - |
| hearth | maker | physical | True | 0.676 | 40 | 0.6 | 0 | 11 | 0 | 271.75 | 0 | 0.434 | - |
| kettle-co | maker | physical | True | 0.622 | 39 | 0.526 | 0 | 7 | 0 | 177.62 | 0 | 0.273 | - |
| loomworks | maker | physical | True | 0.798 | 22 | 0.818 | 0 | 4 | 0 | 142.29 | 0 | 0.524 | - |
| circuitry | maker | physical | True | 0.597 | 1 | 0.0 | 0 | 1 | 0 | 70.6 | 0 | 0.048 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.02 | 22 | 2 | 9 | 67.67 | 0 | 0.01 | scam-risk |
| beanery | maker | physical | True | 0.781 | 7 | 0.0 | 1 | 2 | 0 | 41.88 | 0 | 0.1 | - |
| pitchside | media | information | True | 0.747 | 42 | 0.714 | 0 | 7 | 0 | 27.43 | 0 | 0.379 | - |
| macro-desk | media | information | True | 0.664 | 51 | 0.451 | 0 | 3 | 0 | 14.8 | 0 | 0.238 | - |
| wok-and-whisk | media | information | True | 0.709 | 84 | 0.631 | 0 | 4 | 0 | 13.49 | 0 | 0.42 | - |
| inference-weekly | media | information | True | 0.574 | 40 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0.114 | - |
| lab-notes | media | information | True | 0.926 | 50 | 0.52 | 0 | 0 | 0 | 0 | 0 | 0.252 | - |
| alpha-leaks | media | information | False | 0.25 | 56 | 0.273 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 69 | 0.565 | 0 | 0 | 0 | 0 | 0 | 0.467 | - |
| trail-tested | reviewer | information | True | 0.8 | 52 | 0.635 | 0 | 0 | 0 | 0 | 0 | 0.433 | - |
| deal-radar | reviewer | information | False | 0.1 | 10 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.218 | - |
| millworks | supplier | physical | True | 0.778 | 16 | 1.0 | 0 | 4 | 0 | 1317.39 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.624 | 18 | 0.944 | 0 | 1 | 0 | 938.88 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.678 | 19 | 0.944 | 0 | 1 | 0 | 928.53 | 0 | 0.787 | - |
| terra-agri | supplier | physical | True | 0.625 | 23 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Patagonia trek log: principal's interest in 'travel' is 0.75; utility 0.69; recommended by a friend
- `accept` night train guide: principal's interest in 'travel' is 0.75; utility 0.66
- `accept` [report] night train guide: principal's interest in 'travel' is 0.75; utility 0.65
- `reject` wool socks: relevant, but attention for this tick is used up
- `reject` [test] sci-fi novel: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.63; utility 0.51; x_rank position 1
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.70; utility 0.67; x_rank position 3
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `accept` [report] exoplanet roundup: principal's interest in 'science' is 0.90; utility 0.83
- `accept` poetry collection: principal's interest in 'books' is 0.87; utility 0.83
- `accept` rain jacket: exploring 'apparel', which the principal never rated
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 79%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.62, list 6.93 vs limit 15.25; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 28.71 vs limit 62.81
