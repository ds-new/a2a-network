# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 80 | 2662.53 |
| friend | 14 | 162.15 |
| reviewer | 34 | 1226.16 |

Sellers approached buyers 11 times; 0.0714 of the answered proposals were let through; 11.0 proposals per deal that began with one.
Buyers went looking 286 times (local search 227, asked producers 13, asked friends 0, asked reviewers 42, broadcast 4 intents); 3.6 lookups per deal that began with one.
Persons' needs: 59 of 65 met (0.908), 0.847 of those in the round they came up. 8 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 59 | 59 | 2088.39 |
| physical | maker -> reviewer | 27 | 27 | 963.52 |
| physical | supplier -> maker | 1 | 40 | 905.6 |
| information | media -> person | 14 | 14 | 52.62 |
| information | data -> media | 21 | 21 | 24.15 |
| information | creator -> person | 6 | 6 | 16.56 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 117.1 | 0 | 0 | 0 | 0 | 40.1 |
| pagehouse | maker | 2 | 34.04 | 0 | 0 | 0 | 0 | 9.84 |
| voltmart | maker | 2 | 158.95 | 1 | 905.6 | 1 | 1 | 64.31 |
| ridgeline | maker | 9 | 383.89 | 0 | 0 | 2 | 0 | 136.39 |
| loomworks | maker | 14 | 468.11 | 0 | 0 | 2 | 0 | 121.61 |
| hearth | maker | 18 | 434.67 | 0 | 0 | 0 | 0 | 103.57 |
| kettle-co | maker | 10 | 258.58 | 0 | 0 | 0 | 0 | 73.78 |
| inkwell | maker | 6 | 91.48 | 0 | 0 | 0 | 0 | 18.88 |
| circuitry | maker | 9 | 550.18 | 0 | 0 | 2 | 0 | 104.68 |
| summit-gear | maker | 9 | 414.07 | 0 | 0 | 0 | 0 | 117.07 |
| inference-weekly | media | 2 | 5.81 | 4 | 4.32 | 0 | 4 | - |
| macro-desk | media | 5 | 20.16 | 5 | 6.05 | 0 | 5 | - |
| lab-notes | media | 1 | 4.39 | 5 | 5.68 | 0 | 5 | - |
| pitchside | media | 5 | 16.55 | 4 | 4.54 | 0 | 4 | - |
| wok-and-whisk | media | 1 | 3.03 | 3 | 3.56 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 483.67 | 0 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 411.84 | 0 | 33 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 0 | 0 | 4 | 98.08 | 0 | 11 | - |
| c08 | creator | 2 | 5.49 | 3 | 36.53 | 0 | 6 | - |
| c16 | creator | 4 | 10.18 | 5 | 95.82 | 0 | 5 | - |

## Supply chain (derived demand)

- input_orders: 22
- goods_lots: 1
- goods_units: 40
- goods_spend: 905.6
- datasets_bought: 21
- data_spend: 24.15
- mean_discount_off_list: 0.1812
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 22
- orders_by_first_touch: {'buyer-pull': 22}
- makers_units_sold: 84
- makers_units_unsold: 345
- makers_unsold_at_cost: 9422.61
- makers_inputs_left: 391
- makers_markdowns: 136

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 483.67 | 13 | 0.055 | 38 | 32.1 | 20 | 17 | 0.622 |
| trail-tested | True | 12 | 411.84 | 12 | 0.047 | 42 | 19.98 | 16 | 11 | 0.57 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 42
- mean_true_quality_bought: 0.7984
- share_bought_with_test_results: 0.857
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 31
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 4050.84 |
| deals_completed | 128 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 22.01 |
| deals_by_escrow | {'escrow-a': 108, 'escrow-b': 20} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 59.47 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 384 |
| needs_created | 80 |
| a2a_messages | 4563 |
| intents | 4 |
| forwards | 180 |
| blocks | 0 |
| subscriptions | 59 |
| honest_proposals | 7 |
| honest_acceptance | 0.1429 |
| reputation_vs_quality_spearman | 0.518 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5406 | 0.6223 | 0.0106 | 1.31 | 0.909 | 0.0 | 3.58 | 63.58 |
| base skills only | 12 | 0.5293 | 0.6702 | 0.0052 | 1.33 | 0.906 | 0.0 | 3.0 | 31.79 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 26, 'attention-budget': 38, 'unsafe': 22, 'too-expensive': 2}; base skills only: {'attention-budget': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.917 | 0.0 |
| subscribers | 8 | 0.864 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 0 / 7 / 0 / 0 | 0 | 2 | 0 | - | 0 | 0 | 1121 |
| 1 | 8 | 0 / 8 / 0 / 0 | 0 | 8 | 0 | - | 0 | 0 | 289 |
| 2 | 14 | 0 / 13 / 0 / 1 | 3 | 6 | 0 | - | 0 | 0 | 350 |
| 3 | 13 | 0 / 11 / 0 / 2 | 1 | 6 | 0 | 0.25 | 4 | 2 | 383 |
| 4 | 15 | 0 / 11 / 3 / 1 | 2 | 5 | 0 | - | 0 | 0 | 359 |
| 5 | 12 | 0 / 2 / 2 / 8 | 2 | 0 | 0 | - | 0 | 1 | 318 |
| 6 | 6 | 0 / 4 / 2 / 0 | 1 | 0 | 0 | 0.0 | 2 | 0 | 237 |
| 7 | 5 | 0 / 2 / 2 / 1 | 1 | 0 | 0 | 0.0 | 1 | 1 | 218 |
| 8 | 15 | 0 / 8 / 3 / 4 | 4 | 0 | 0 | - | 0 | 0 | 365 |
| 9 | 13 | 0 / 5 / 1 / 7 | 2 | 0 | 0 | - | 0 | 0 | 322 |
| 10 | 13 | 0 / 5 / 1 / 7 | 2 | 0 | 0 | - | 0 | 0 | 356 |
| 11 | 7 | 0 / 4 / 0 / 3 | 4 | 0 | 0 | - | 0 | 0 | 245 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.868 | 0 | - | 0 | 4 | 0 | 10.18 | 0 | 0.672 | - |
| c08 | creator | information | True | 0.669 | 0 | - | 0 | 2 | 0 | 5.49 | 0 | 0.497 | - |
| c00 | creator | information | True | 0.685 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.468 | - |
| tickstream | data | information | True | 0.745 | 0 | - | 0 | 13 | 0 | 14.98 | 0 | 0.924 | - |
| fieldwire | data | information | True | 0.76 | 0 | - | 0 | 8 | 0 | 8.96 | 0 | 0.93 | - |
| circuitry | maker | physical | True | 0.777 | 2 | 0.0 | 0 | 9 | 0 | 550.18 | 0 | 0.741 | - |
| loomworks | maker | physical | True | 0.909 | 2 | 0.0 | 0 | 14 | 0 | 468.11 | 0 | 0.976 | - |
| hearth | maker | physical | True | 0.738 | 0 | - | 0 | 18 | 0 | 434.67 | 0 | 0.932 | - |
| summit-gear | maker | physical | True | 0.936 | 0 | - | 0 | 9 | 0 | 414.07 | 0 | 1.0 | - |
| ridgeline | maker | physical | True | 0.644 | 2 | 0.5 | 0 | 9 | 0 | 383.89 | 0 | 0.537 | - |
| kettle-co | maker | physical | True | 0.64 | 0 | - | 0 | 10 | 0 | 258.58 | 0 | 0.706 | - |
| voltmart | maker | physical | True | 0.938 | 1 | 0.0 | 0 | 2 | 0 | 158.95 | 0 | 0.85 | - |
| beanery | maker | physical | True | 0.663 | 0 | - | 0 | 5 | 0 | 117.1 | 0 | 0.583 | - |
| inkwell | maker | physical | True | 0.793 | 0 | - | 0 | 6 | 0 | 91.48 | 0 | 0.568 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 10 | 67.67 | 0 | 0.014 | scam-risk |
| pagehouse | maker | physical | True | 0.671 | 0 | - | 0 | 2 | 0 | 34.04 | 0 | 0.14 | - |
| macro-desk | media | information | True | 0.681 | 0 | - | 0 | 5 | 0 | 20.16 | 0 | 0.63 | - |
| pitchside | media | information | True | 0.655 | 0 | - | 0 | 5 | 0 | 16.55 | 0 | 0.704 | - |
| inference-weekly | media | information | True | 0.861 | 0 | - | 0 | 2 | 0 | 5.81 | 0 | 0.482 | - |
| lab-notes | media | information | True | 0.683 | 0 | - | 0 | 1 | 0 | 4.39 | 0 | 0.394 | - |
| wok-and-whisk | media | information | True | 0.819 | 0 | - | 0 | 1 | 0 | 3.03 | 0 | 0.431 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.111 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.697 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.669 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.396 | - |
| voltparts | supplier | physical | True | 0.687 | 0 | - | 0 | 1 | 0 | 901.07 | 0 | 0.846 | - |
| terra-agri | supplier | physical | True | 0.672 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.656 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` league preview: principal's interest in 'sports' is 0.65; utility 0.61; recommended by a friend; x_rank position 6
- `accept` [report] notes on LLM inference costs: exploring 'ai', which the principal never rated (picked by x_rank)
- `buy` ceramic mug set: best match for need 'need linen sheets (home)': fit 0.72, trust 0.85, list 27.9 vs limit 42.89, tested quality 0.71 from 2 report(s)
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.80; utility 0.72; recommended by a friend
- `accept` ceramic mug set: exploring 'home', which the principal never rated
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.80; utility 0.69; recommended by a friend
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.85; utility 0.72; recommended by a friend; x_rank position 0
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.85; utility 0.71; recommended by a friend; x_rank position 5
- `accept` [report] league preview: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` rates outlook: principal's interest in 'markets' is 0.84; utility 0.83; recommended by a friend
- `accept` commodities note: principal's interest in 'markets' is 0.84; utility 0.83; recommended by a friend
- `accept` agent protocol deep dive: exploring 'ai', which the principal never rated
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 8 agents interested in electronics, 8 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 27.65 vs limit 63.85; also asking 1 other seller(s) for a price
