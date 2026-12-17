# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 117 | 6367.71 |
| buyer-pull | 59 | 1903.65 |
| friend | 20 | 512.73 |
| reviewer | 0 | 0 |

Sellers approached buyers 1662 times; 0.4339 of the answered proposals were let through; 14.2 proposals per deal that began with one.
Buyers went looking 260 times (local search 233, asked producers 21, asked friends 0, asked reviewers 0, broadcast 6 intents); 4.4 lookups per deal that began with one.
Persons' needs: 64 of 72 met (0.889), 0.828 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 125 | 125 | 4554.76 |
| physical | supplier -> maker | 6 | 240 | 3234.0 |
| physical | maker -> reviewer | 25 | 25 | 896.22 |
| information | media -> person | 13 | 13 | 54.28 |
| information | creator -> person | 13 | 13 | 28.94 |
| information | data -> media | 14 | 14 | 15.89 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 34, 'media': 175, 'reviewer': 71, 'creator': 76}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 23.75 | 0 | 0 | 7 | 0 | 8.35 |
| pagehouse | maker | 24 | 409.0 | 1 | 211.6 | 53 | 1 | 118.6 |
| voltmart | maker | 19 | 1334.4 | 1 | 933.2 | 49 | 0 | 393.9 |
| ridgeline | maker | 35 | 1397.41 | 1 | 452.8 | 89 | 1 | 399.16 |
| loomworks | maker | 6 | 214.5 | 1 | 454.8 | 21 | 1 | 66.0 |
| hearth | maker | 9 | 208.63 | 0 | 0 | 39 | 0 | 62.33 |
| kettle-co | maker | 11 | 272.67 | 0 | 0 | 39 | 0 | 72.47 |
| inkwell | maker | 20 | 363.8 | 1 | 210 | 47 | 1 | 121.8 |
| circuitry | maker | 4 | 256.65 | 1 | 971.6 | 3 | 0 | 58.65 |
| summit-gear | maker | 19 | 848.62 | 0 | 0 | 35 | 0 | 221.62 |
| inference-weekly | media | 0 | 0 | 3 | 3.34 | 40 | 1 | - |
| macro-desk | media | 4 | 19.72 | 3 | 3.32 | 52 | 9 | - |
| lab-notes | media | 1 | 4.82 | 4 | 4.44 | 55 | 3 | - |
| pitchside | media | 3 | 11.51 | 2 | 2.4 | 44 | 2 | - |
| wok-and-whisk | media | 5 | 17.54 | 2 | 2.39 | 85 | 11 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 478.79 | 63 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 349.42 | 47 | 30 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 10 | 2 | - |
| c00 | creator | 5 | 10.88 | 8 | 132.51 | 24 | 2 | - |
| c08 | creator | 3 | 7.12 | 4 | 89.0 | 53 | 7 | - |
| c16 | creator | 5 | 9.79 | 8 | 324.8 | 39 | 10 | - |

## Supply chain (derived demand)

- input_orders: 20
- goods_lots: 6
- goods_units: 240
- goods_spend: 3234.0
- datasets_bought: 14
- data_spend: 15.89
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 1.67
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 22
- orders_by_first_touch: {'buyer-pull': 1, 'seller-push': 19}
- makers_units_sold: 148
- makers_units_unsold: 445
- makers_unsold_at_cost: 11224.15
- makers_inputs_left: 427
- makers_markdowns: 140

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 478.79 | 13 | 0.024 | 0 | 0 | 0 | 20 | 0.69 |
| trail-tested | True | 10 | 349.42 | 10 | 0.038 | 0 | 0 | 0 | 17 | 0.636 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 35
- mean_true_quality_bought: 0.7332
- share_bought_with_test_results: 0.771
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8784.09 |
| deals_completed | 196 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 49.8 |
| deals_by_escrow | {'escrow-a': 128, 'escrow-b': 68} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 22.23 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 408 |
| needs_created | 84 |
| a2a_messages | 8846 |
| intents | 6 |
| forwards | 329 |
| blocks | 22 |
| subscriptions | 129 |
| honest_proposals | 1000 |
| honest_acceptance | 0.6878 |
| reputation_vs_quality_spearman | 0.556 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5331 | 0.6578 | 0.0285 | 3.65 | 0.861 | 0.0 | 6.17 | 77.96 |
| base skills only | 12 | 0.5359 | 0.6667 | 0.0092 | 3.02 | 0.917 | 0.0 | 6.42 | 69.33 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 174, 'off-topic': 77, 'unsafe': 101, 'too-expensive': 36}; base skills only: {'off-topic': 6, 'disliked-category': 4, 'attention-budget': 73, 'too-expensive': 13, 'unsafe': 49, 'not-shippable': 7}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.878 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.838 | 75.2 |
| subscribers | 8 | 0.962 | 33.0 |
| private | 3 | 0.889 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 3 | 0 | 0.963 | 27 | 36 | 1189 |
| 1 | 19 | 10 / 9 / 0 / 0 | 2 | 4 | 0 | 0.7264 | 106 | 52 | 823 |
| 2 | 18 | 5 / 9 / 4 / 0 | 2 | 6 | 0 | 0.6389 | 108 | 60 | 791 |
| 3 | 31 | 18 / 7 / 6 / 0 | 1 | 6 | 0 | 0.6783 | 115 | 61 | 956 |
| 4 | 21 | 14 / 7 / 0 / 0 | 3 | 6 | 0 | 0.6504 | 124 | 61 | 879 |
| 5 | 18 | 16 / 0 / 2 / 0 | 1 | 0 | 0 | 0.6198 | 124 | 61 | 763 |
| 6 | 12 | 8 / 3 / 1 / 0 | 6 | 0 | 0 | 0.875 | 32 | 50 | 489 |
| 7 | 9 | 3 / 6 / 0 / 0 | 2 | 0 | 0 | 0.7333 | 15 | 42 | 356 |
| 8 | 6 | 3 / 2 / 1 / 0 | 1 | 0 | 0 | 0.75 | 12 | 43 | 317 |
| 9 | 21 | 14 / 6 / 1 / 0 | 0 | 0 | 0 | 0.6667 | 118 | 42 | 751 |
| 10 | 18 | 11 / 5 / 2 / 0 | 2 | 0 | 0 | 0.6449 | 108 | 42 | 741 |
| 11 | 18 | 15 / 0 / 3 / 0 | 0 | 0 | 0 | 0.7545 | 111 | 42 | 791 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.666 | 24 | 0.667 | 0 | 5 | 0 | 10.88 | 0 | 0.312 | - |
| c16 | creator | information | True | 0.541 | 39 | 0.538 | 0 | 5 | 0 | 9.79 | 0 | 0.378 | - |
| c08 | creator | information | True | 0.66 | 53 | 0.736 | 0 | 3 | 0 | 7.12 | 0 | 0.303 | - |
| tickstream | data | information | True | 0.719 | 21 | 0.81 | 0 | 8 | 0 | 8.92 | 0 | 0.474 | - |
| fieldwire | data | information | True | 0.694 | 19 | 0.895 | 0 | 6 | 0 | 6.83 | 0 | 0.587 | - |
| ridgeline | maker | physical | True | 0.783 | 89 | 0.793 | 0 | 35 | 0 | 1397.41 | 0 | 0.774 | - |
| voltmart | maker | physical | True | 0.778 | 49 | 0.745 | 1 | 19 | 0 | 1334.4 | 0 | 0.688 | - |
| summit-gear | maker | physical | True | 0.746 | 35 | 0.8 | 0 | 19 | 0 | 848.62 | 0 | 0.636 | - |
| pagehouse | maker | physical | True | 0.893 | 53 | 0.792 | 0 | 24 | 0 | 409.0 | 0 | 0.612 | - |
| inkwell | maker | physical | True | 0.9 | 47 | 0.761 | 0 | 20 | 0 | 363.8 | 0 | 0.622 | - |
| kettle-co | maker | physical | True | 0.622 | 39 | 0.615 | 0 | 11 | 0 | 272.67 | 0 | 0.337 | - |
| circuitry | maker | physical | True | 0.597 | 3 | 0.333 | 0 | 4 | 0 | 256.65 | 0 | 0.233 | - |
| loomworks | maker | physical | True | 0.798 | 21 | 0.789 | 0 | 6 | 0 | 214.5 | 0 | 0.472 | - |
| hearth | maker | physical | True | 0.676 | 39 | 0.615 | 0 | 9 | 0 | 208.63 | 0 | 0.308 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.02 | 22 | 2 | 9 | 67.67 | 0 | 0.009 | scam-risk |
| beanery | maker | physical | True | 0.781 | 7 | 0.0 | 1 | 1 | 0 | 23.75 | 0 | 0.061 | - |
| macro-desk | media | information | True | 0.664 | 52 | 0.481 | 0 | 4 | 0 | 19.72 | 0 | 0.202 | - |
| wok-and-whisk | media | information | True | 0.709 | 85 | 0.624 | 0 | 5 | 0 | 17.54 | 0 | 0.394 | - |
| pitchside | media | information | True | 0.747 | 44 | 0.705 | 0 | 3 | 0 | 11.51 | 0 | 0.295 | - |
| lab-notes | media | information | True | 0.926 | 55 | 0.6 | 0 | 1 | 0 | 4.82 | 0 | 0.291 | - |
| inference-weekly | media | information | True | 0.574 | 40 | 0.45 | 0 | 0 | 0 | 0 | 0 | 0.087 | - |
| alpha-leaks | media | information | False | 0.25 | 60 | 0.254 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 63 | 0.635 | 0 | 0 | 0 | 0 | 0 | 0.396 | - |
| trail-tested | reviewer | information | True | 0.8 | 47 | 0.553 | 0 | 0 | 0 | 0 | 0 | 0.365 | - |
| deal-radar | reviewer | information | False | 0.1 | 10 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.191 | - |
| millworks | supplier | physical | True | 0.778 | 16 | 1.0 | 0 | 4 | 0 | 1322.56 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.624 | 18 | 0.944 | 0 | 1 | 0 | 966.74 | 0 | 0.041 | - |
| evergrade | supplier | physical | True | 0.678 | 19 | 0.947 | 0 | 1 | 0 | 928.53 | 0 | 0.671 | - |
| terra-agri | supplier | physical | True | 0.625 | 23 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` history of computing: principal's interest in 'books' is 0.83; utility 0.77
- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.60; utility 0.54; recommended by a friend
- `accept` [report] rail pass hacks: principal's interest in 'travel' is 0.60; utility 0.52; recommended by a friend
- `accept` wool socks: principal's interest in 'apparel' is 0.33; utility 0.31
- `accept` [test] rain jacket: principal's interest in 'apparel' is 0.33; utility 0.27
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.85; utility 0.73; x_rank position 3
- `accept` [report] GPU market weekly: principal's interest in 'ai' is 0.54; utility 0.44; x_rank position 2
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.33; utility 0.32; recommended by a friend
- `accept` [test] single-origin beans: exploring 'coffee', which the principal never rated
- `reject` headlamp: above the principal's price ceiling
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 7 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 71%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.67, list 6.15 vs limit 15.25; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 62%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 28.71 vs limit 65.37
