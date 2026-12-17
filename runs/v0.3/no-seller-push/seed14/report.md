# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 14. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 83 | 3267.14 |
| friend | 18 | 497.42 |
| reviewer | 15 | 373.3 |

Sellers approached buyers 10 times; 0.0769 of the answered proposals were let through; 10.0 proposals per deal that began with one.
Buyers went looking 283 times (local search 231, asked producers 17, asked friends 0, asked reviewers 31, broadcast 4 intents); 3.4 lookups per deal that began with one.
Persons' needs: 41 of 53 met (0.774), 0.854 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 44 | 44 | 1837.74 |
| physical | supplier -> maker | 2 | 80 | 1316.0 |
| physical | maker -> reviewer | 24 | 24 | 867.56 |
| information | media -> person | 17 | 17 | 75.39 |
| information | data -> media | 21 | 21 | 26.15 |
| information | creator -> person | 8 | 8 | 15.02 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 176.65 | 0 | 0 | 0 | 0 | 53.45 |
| pagehouse | maker | 8 | 130.64 | 0 | 0 | 0 | 0 | 33.84 |
| voltmart | maker | 6 | 403.37 | 1 | 879.2 | 1 | 1 | 116.41 |
| ridgeline | maker | 8 | 319.89 | 0 | 0 | 2 | 0 | 97.14 |
| loomworks | maker | 1 | 34.54 | 1 | 436.8 | 1 | 1 | 9.79 |
| hearth | maker | 11 | 290.06 | 0 | 0 | 0 | 0 | 86.01 |
| kettle-co | maker | 2 | 54.97 | 0 | 0 | 0 | 0 | 20.32 |
| inkwell | maker | 4 | 75.23 | 0 | 0 | 0 | 0 | 26.83 |
| circuitry | maker | 15 | 978.55 | 0 | 0 | 2 | 0 | 236.05 |
| summit-gear | maker | 3 | 132.13 | 0 | 0 | 0 | 0 | 33.13 |
| inference-weekly | media | 6 | 22.61 | 4 | 5.48 | 0 | 4 | - |
| macro-desk | media | 3 | 10.21 | 5 | 5.7 | 0 | 5 | - |
| lab-notes | media | 0 | 0 | 5 | 6.64 | 0 | 5 | - |
| pitchside | media | 8 | 38.16 | 4 | 4.9 | 0 | 4 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.43 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 479.35 | 0 | 35 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 320.2 | 0 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 3 | 4.02 | 3 | 14.17 | 0 | 5 | - |
| c08 | creator | 3 | 6.81 | 2 | 20.46 | 0 | 6 | - |
| c16 | creator | 2 | 3.66 | 0 | 0 | 0 | 6 | - |

## Supply chain (derived demand)

- input_orders: 23
- goods_lots: 2
- goods_units: 80
- goods_spend: 1316.0
- datasets_bought: 21
- data_spend: 26.15
- mean_discount_off_list: 0.1564
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 23
- orders_by_first_touch: {'buyer-pull': 23}
- makers_units_sold: 66
- makers_units_unsold: 432
- makers_unsold_at_cost: 11789.78
- makers_inputs_left: 362
- makers_markdowns: 153

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 479.35 | 13 | 0.028 | 31 | 10.53 | 13 | 18 | 0.583 |
| trail-tested | True | 9 | 320.2 | 9 | 0.038 | 29 | 1.48 | 2 | 14 | 0.518 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.7956
- share_bought_with_test_results: 0.724
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 15
- evidence_requests: 31

## Totals

| metric | value |
|---|---|
| gmv | 4137.86 |
| deals_completed | 116 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 23.13 |
| deals_by_escrow | {'escrow-a': 88, 'escrow-b': 28} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 30.2 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 400 |
| needs_created | 65 |
| a2a_messages | 4398 |
| intents | 4 |
| forwards | 294 |
| blocks | 1 |
| subscriptions | 49 |
| honest_proposals | 6 |
| honest_acceptance | 0.1667 |
| reputation_vs_quality_spearman | 0.673 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.49 | 0.6509 | 0.0129 | 1.61 | 0.741 | 0.0 | 3.0 | 36.16 |
| base skills only | 12 | 0.4623 | 0.6 | 0.0057 | 1.22 | 0.808 | 0.0 | 2.75 | 34.01 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 51, 'off-topic': 37, 'too-expensive': 5, 'unsafe': 44}; base skills only: {'not-shippable': 20, 'unsafe': 8, 'off-topic': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.731 | 0.0 |
| subscribers | 8 | 0.737 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 4 | 0 | - | 0 | 0 | 1061 |
| 1 | 11 | 0 / 11 / 0 / 0 | 1 | 4 | 0 | - | 0 | 0 | 389 |
| 2 | 18 | 0 / 15 / 2 / 1 | 3 | 6 | 0 | - | 0 | 1 | 410 |
| 3 | 12 | 0 / 11 / 0 / 1 | 1 | 6 | 0 | 0.5 | 2 | 0 | 314 |
| 4 | 9 | 0 / 8 / 1 / 0 | 3 | 4 | 0 | 0.0 | 3 | 2 | 282 |
| 5 | 7 | 0 / 5 / 1 / 1 | 3 | 0 | 0 | 0.0 | 1 | 1 | 244 |
| 6 | 8 | 0 / 4 / 3 / 1 | 2 | 0 | 0 | - | 0 | 0 | 289 |
| 7 | 9 | 0 / 4 / 3 / 2 | 1 | 0 | 0 | - | 0 | 0 | 278 |
| 8 | 8 | 0 / 4 / 3 / 1 | 1 | 0 | 0 | - | 0 | 0 | 252 |
| 9 | 10 | 0 / 3 / 4 / 3 | 2 | 0 | 0 | - | 0 | 0 | 300 |
| 10 | 11 | 0 / 7 / 1 / 3 | 3 | 0 | 0 | - | 0 | 0 | 307 |
| 11 | 8 | 0 / 6 / 0 / 2 | 3 | 0 | 0 | - | 0 | 0 | 272 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.721 | 0 | - | 0 | 3 | 0 | 6.81 | 0 | 0.375 | - |
| c00 | creator | information | True | 0.703 | 0 | - | 0 | 3 | 0 | 4.02 | 0 | 0.696 | - |
| c16 | creator | information | True | 0.507 | 0 | - | 0 | 2 | 0 | 3.66 | 0 | 0.205 | - |
| tickstream | data | information | True | 0.761 | 0 | - | 0 | 13 | 0 | 16.41 | 0 | 0.997 | - |
| fieldwire | data | information | True | 0.815 | 0 | - | 0 | 8 | 0 | 9.53 | 0 | 0.9 | - |
| circuitry | maker | physical | True | 0.597 | 2 | 0.0 | 0 | 15 | 0 | 978.55 | 0 | 0.98 | - |
| voltmart | maker | physical | True | 0.788 | 1 | 0.0 | 0 | 6 | 0 | 403.37 | 0 | 0.975 | - |
| ridgeline | maker | physical | True | 0.941 | 2 | 0.0 | 0 | 8 | 0 | 319.89 | 0 | 0.685 | - |
| hearth | maker | physical | True | 0.805 | 0 | - | 0 | 11 | 0 | 290.06 | 0 | 0.796 | - |
| beanery | maker | physical | True | 0.872 | 0 | - | 0 | 8 | 0 | 176.65 | 0 | 0.705 | - |
| summit-gear | maker | physical | True | 0.76 | 0 | - | 0 | 3 | 0 | 132.13 | 0 | 0.388 | - |
| pagehouse | maker | physical | True | 0.816 | 0 | - | 0 | 8 | 0 | 130.64 | 0 | 0.647 | - |
| inkwell | maker | physical | True | 0.591 | 0 | - | 0 | 4 | 0 | 75.23 | 0 | 0.365 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 7 | 67.67 | 0 | 0.023 | scam-risk |
| kettle-co | maker | physical | True | 0.658 | 0 | - | 0 | 2 | 0 | 54.97 | 0 | 0.11 | - |
| loomworks | maker | physical | True | 0.899 | 1 | 1.0 | 0 | 1 | 0 | 34.54 | 0 | 0.689 | - |
| pitchside | media | information | True | 0.926 | 0 | - | 0 | 8 | 0 | 38.16 | 0 | 0.806 | - |
| inference-weekly | media | information | True | 0.746 | 0 | - | 0 | 6 | 0 | 22.61 | 0 | 0.766 | - |
| macro-desk | media | information | True | 0.558 | 0 | - | 0 | 3 | 0 | 10.21 | 0 | 0.449 | - |
| lab-notes | media | information | True | 0.558 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.36 | - |
| wok-and-whisk | media | information | True | 0.567 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.35 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.162 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.663 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.598 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.378 | - |
| voltparts | supplier | physical | True | 0.739 | 0 | - | 0 | 1 | 0 | 874.8 | 0 | 0.951 | - |
| evergrade | supplier | physical | True | 0.725 | 0 | - | 0 | 1 | 0 | 434.62 | 0 | 0.706 | - |
| terra-agri | supplier | physical | True | 0.929 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.83 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` transfer rumours: principal's interest in 'sports' is 0.90; utility 0.85; recommended by a friend; x_rank position 0
- `accept` league preview: principal's interest in 'sports' is 0.90; utility 0.85; recommended by a friend; x_rank position 4
- `accept` espresso blend: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` [report] FX weekly: principal's interest in 'markets' is 0.42; utility 0.37
- `accept` earnings preview: principal's interest in 'markets' is 0.42; utility 0.33
- `accept` portable ssd: exploring 'electronics', which the principal never rated
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.44; utility 0.36; x_rank position 2
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` spice blending: relevant, but attention for this tick is used up
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.95; utility 0.77
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.95; utility 0.77
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.88; utility 0.85; recommended by a friend
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 7 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 26.48 vs limit 52.4; also asking 1 other seller(s) for a price
