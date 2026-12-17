# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 264 | 11655.18 |
| buyer-pull | 60 | 1683.37 |
| friend | 67 | 1379.95 |
| reviewer | 42 | 1638.6 |

Sellers approached buyers 3324 times; 0.5373 of the answered proposals were let through; 12.6 proposals per deal that began with one.
Buyers went looking 652 times (local search 523, asked producers 27, asked friends 0, asked reviewers 96, broadcast 6 intents); 10.9 lookups per deal that began with one.
Persons' needs: 144 of 157 met (0.917), 0.826 of those in the round they came up. 17 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 301 | 301 | 10639.99 |
| physical | supplier -> maker | 10 | 400 | 4523.6 |
| physical | maker -> reviewer | 21 | 21 | 833.72 |
| information | media -> person | 60 | 60 | 257.08 |
| information | creator -> person | 28 | 28 | 87.71 |
| information | data -> media | 13 | 13 | 15.0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 459, 'reviewer': 177, 'creator': 167}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 17 | 360.39 | 0 | 0 | 63 | 0 | 98.59 |
| pagehouse | maker | 42 | 737.28 | 2 | 437.2 | 114 | 2 | 236.94 |
| voltmart | maker | 40 | 2865.97 | 1 | 880 | 84 | 0 | 885.97 |
| ridgeline | maker | 47 | 1904.67 | 1 | 450.8 | 155 | 1 | 634.84 |
| loomworks | maker | 18 | 653.59 | 1 | 451.6 | 63 | 1 | 219.14 |
| hearth | maker | 38 | 929.6 | 1 | 273.2 | 164 | 1 | 286.65 |
| kettle-co | maker | 49 | 1188.08 | 1 | 277.2 | 159 | 1 | 360.33 |
| inkwell | maker | 26 | 467.95 | 1 | 211.6 | 110 | 1 | 157.28 |
| circuitry | maker | 7 | 468.59 | 1 | 943.6 | 38 | 0 | 122.09 |
| summit-gear | maker | 36 | 1598.85 | 1 | 598.4 | 129 | 1 | 413.89 |
| inference-weekly | media | 4 | 19.71 | 2 | 2.16 | 122 | 0 | - |
| macro-desk | media | 14 | 72.22 | 4 | 4.54 | 134 | 3 | - |
| lab-notes | media | 8 | 33.66 | 3 | 3.55 | 174 | 1 | - |
| pitchside | media | 16 | 59.84 | 3 | 3.71 | 94 | 11 | - |
| wok-and-whisk | media | 18 | 62.38 | 1 | 1.04 | 167 | 19 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 453.13 | 132 | 46 | - |
| trail-tested | reviewer | 0 | 0 | 8 | 312.58 | 126 | 42 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 31 | 2 | - |
| c00 | creator | 5 | 10.74 | 6 | 117.44 | 89 | 6 | - |
| c23 | creator | 18 | 55.99 | 4 | 101.5 | 76 | 7 | - |
| c45 | creator | 5 | 16.75 | 5 | 204.45 | 96 | 6 | - |

## Supply chain (derived demand)

- input_orders: 23
- goods_lots: 10
- goods_units: 400
- goods_spend: 4523.6
- datasets_bought: 13
- data_spend: 15.0
- mean_discount_off_list: 0.1698
- quotes_compared_per_order: 1.8
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 25
- orders_by_first_touch: {'seller-push': 23}
- makers_units_sold: 320
- makers_units_unsold: 420
- makers_unsold_at_cost: 10298.92
- makers_inputs_left: 440
- makers_markdowns: 117

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 453.13 | 11 | 0.025 | 96 | 84.32 | 40 | 51 | 0.649 |
| trail-tested | True | 8 | 312.58 | 8 | 0.045 | 96 | 33.76 | 21 | 42 | 0.59 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 95
- mean_true_quality_bought: 0.789
- share_bought_with_test_results: 0.874
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 57
- evidence_requests: 96

## Totals

| metric | value |
|---|---|
| gmv | 16357.1 |
| deals_completed | 433 |
| deals_refunded | 23 |
| platform_fee | 0.0 |
| escrow_fees | 90.9 |
| deals_by_escrow | {'escrow-a': 336, 'escrow-b': 97} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 176.43 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 389 |
| needs_created | 196 |
| a2a_messages | 19909 |
| intents | 6 |
| forwards | 1420 |
| blocks | 44 |
| subscriptions | 386 |
| honest_proposals | 2405 |
| honest_acceptance | 0.6995 |
| reputation_vs_quality_spearman | 0.493 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 34 | 0.5602 | 0.6724 | 0.0246 | 3.59 | 0.915 | 0.0 | 6.15 | 72.05 |
| base skills only | 34 | 0.5444 | 0.6516 | 0.0327 | 3.15 | 0.92 | 0.0 | 5.29 | 56.03 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 184, 'too-expensive': 41, 'attention-budget': 339, 'unsafe': 221}; base skills only: {'off-topic': 25, 'too-expensive': 37, 'disliked-category': 17, 'not-shippable': 20, 'attention-budget': 247, 'unsafe': 128}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.895 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 41 | 0.909 | 63.4 |
| subscribers | 20 | 0.926 | 22.1 |
| private | 7 | 0.933 | 5.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 18 | 5 / 9 / 4 / 0 | 0 | 4 | 0 | 0.8625 | 80 | 57 | 2787 |
| 1 | 46 | 28 / 13 / 1 / 4 | 2 | 6 | 0 | 0.7312 | 255 | 60 | 1784 |
| 2 | 46 | 26 / 6 / 11 / 3 | 2 | 6 | 0 | 0.636 | 275 | 60 | 1970 |
| 3 | 41 | 28 / 8 / 3 / 2 | 2 | 2 | 0 | 0.6447 | 275 | 62 | 1841 |
| 4 | 53 | 39 / 6 / 3 / 5 | 5 | 3 | 0 | 0.7059 | 274 | 61 | 1937 |
| 5 | 56 | 37 / 2 / 12 / 5 | 3 | 0 | 1 | 0.6803 | 271 | 60 | 1958 |
| 6 | 31 | 17 / 2 / 6 / 6 | 3 | 0 | 0 | 0.7119 | 120 | 60 | 1197 |
| 7 | 19 | 3 / 5 / 6 / 5 | 1 | 0 | 1 | 0.7083 | 72 | 60 | 923 |
| 8 | 15 | 6 / 2 / 3 / 4 | 2 | 0 | 0 | 0.6949 | 59 | 61 | 814 |
| 9 | 36 | 27 / 2 / 5 / 2 | 1 | 0 | 0 | 0.739 | 250 | 60 | 1567 |
| 10 | 37 | 27 / 1 / 7 / 2 | 1 | 0 | 0 | 0.6932 | 253 | 60 | 1592 |
| 11 | 35 | 21 / 4 / 6 / 4 | 1 | 0 | 0 | 0.7202 | 221 | 60 | 1539 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c23 | creator | information | True | 0.713 | 76 | 0.618 | 0 | 18 | 0 | 55.99 | 0 | 0.419 | - |
| c45 | creator | information | True | 0.83 | 96 | 0.583 | 0 | 5 | 0 | 16.75 | 0 | 0.403 | - |
| c00 | creator | information | True | 0.666 | 89 | 0.719 | 0 | 5 | 0 | 10.74 | 0 | 0.427 | - |
| fieldwire | data | information | True | 0.694 | 16 | 0.875 | 0 | 7 | 0 | 7.77 | 0 | 0.669 | - |
| tickstream | data | information | True | 0.719 | 21 | 0.95 | 0 | 6 | 0 | 7.1 | 0 | 0.624 | - |
| voltmart | maker | physical | True | 0.778 | 84 | 0.738 | 0 | 40 | 0 | 2865.97 | 0 | 0.794 | - |
| ridgeline | maker | physical | True | 0.783 | 155 | 0.727 | 0 | 47 | 0 | 1904.67 | 0 | 0.81 | - |
| summit-gear | maker | physical | True | 0.746 | 129 | 0.805 | 0 | 36 | 0 | 1598.85 | 0 | 0.713 | - |
| kettle-co | maker | physical | True | 0.622 | 159 | 0.722 | 0 | 49 | 0 | 1188.08 | 0 | 0.722 | - |
| hearth | maker | physical | True | 0.676 | 164 | 0.822 | 0 | 38 | 0 | 929.6 | 0 | 0.636 | - |
| pagehouse | maker | physical | True | 0.893 | 114 | 0.877 | 0 | 42 | 0 | 737.28 | 0 | 0.711 | - |
| loomworks | maker | physical | True | 0.798 | 63 | 0.839 | 0 | 18 | 0 | 653.59 | 0 | 0.551 | - |
| circuitry | maker | physical | True | 0.597 | 38 | 0.611 | 0 | 7 | 0 | 468.59 | 0 | 0.437 | - |
| inkwell | maker | physical | True | 0.9 | 110 | 0.781 | 0 | 26 | 0 | 467.95 | 0 | 0.562 | - |
| beanery | maker | physical | True | 0.781 | 63 | 0.639 | 1 | 17 | 0 | 360.39 | 0 | 0.441 | - |
| brandz-outlet | maker | physical | False | 0.05 | 721 | 0.054 | 35 | 2 | 16 | 67.67 | 0 | 0.003 | scam-risk |
| macro-desk | media | information | True | 0.664 | 134 | 0.591 | 0 | 14 | 0 | 72.22 | 0 | 0.419 | - |
| wok-and-whisk | media | information | True | 0.709 | 167 | 0.602 | 0 | 18 | 0 | 62.38 | 0 | 0.498 | - |
| pitchside | media | information | True | 0.747 | 94 | 0.617 | 0 | 16 | 0 | 59.84 | 0 | 0.438 | - |
| lab-notes | media | information | True | 0.926 | 174 | 0.546 | 0 | 8 | 0 | 33.66 | 0 | 0.457 | - |
| inference-weekly | media | information | True | 0.574 | 122 | 0.664 | 0 | 4 | 0 | 19.71 | 0 | 0.285 | - |
| alpha-leaks | media | information | False | 0.25 | 167 | 0.285 | 6 | 0 | 7 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 132 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.367 | - |
| trail-tested | reviewer | information | True | 0.8 | 126 | 0.563 | 0 | 0 | 0 | 0 | 0 | 0.33 | - |
| deal-radar | reviewer | information | False | 0.1 | 31 | 0.581 | 0 | 0 | 0 | 0 | 0 | 0.18 | - |
| millworks | supplier | physical | True | 0.778 | 16 | 1.0 | 0 | 5 | 0 | 1914.38 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.624 | 20 | 1.0 | 0 | 2 | 0 | 1814.48 | 0 | 0.823 | - |
| terra-agri | supplier | physical | True | 0.625 | 24 | 1.0 | 0 | 3 | 0 | 772.11 | 0 | 0.894 | - |
| evergrade | supplier | physical | True | 0.678 | 19 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` CRISPR explainer: principal's interest in 'science' is 0.54; utility 0.50; recommended by a friend
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.32; utility 0.30; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.80; utility 0.77
- `accept` ultralight tent: principal's interest in 'outdoor' is 0.77; utility 0.54
- `accept` ceramic mug set: exploring 'home', which the principal never rated
- `accept` [report] notes on LLM inference costs: principal's interest in 'ai' is 0.61; utility 0.56; recommended by a friend
- `accept` [report] notes on LLM inference costs: principal's interest in 'ai' is 0.61; utility 0.54
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.61; utility 0.51
- `accept` CRISPR explainer: principal's interest in 'science' is 0.70; utility 0.69; recommended by a friend
- `accept` [test] portable ssd: principal's interest in 'electronics' is 0.77; utility 0.63
- `reject` agent protocol deep dive: does not match what the principal likes
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 17 agents interested in coffee, 13 not reached yet, 0 open intents, acceptance so far 57%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 6.15 vs limit 15.87; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.71, list 6.93 vs limit 18.55
- `produce` electronics: 15 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 82%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 26.56 vs limit 70.73
