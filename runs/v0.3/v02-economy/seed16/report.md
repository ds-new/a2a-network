# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 16. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 71 | 1650.26 |
| buyer-pull | 34 | 1266.03 |
| friend | 23 | 502.34 |
| reviewer | 0 | 0 |

Sellers approached buyers 906 times; 0.4972 of the answered proposals were let through; 12.8 proposals per deal that began with one.
Buyers went looking 252 times (local search 204, asked producers 7, asked friends 5, asked reviewers 34, broadcast 2 intents); 7.4 lookups per deal that began with one.
Persons' needs: 42 of 56 met (0.75), 0.81 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 102 | 102 | 3303.95 |
| information | media -> person | 26 | 26 | 114.68 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 226}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|

## Supply chain (derived demand)

- input_orders: 0
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 0
- data_spend: 0
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 0
- orders_by_first_touch: {}
- makers_units_sold: 0
- makers_units_unsold: 0
- makers_unsold_at_cost: 0
- makers_inputs_left: 0
- makers_markdowns: 0

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.8564
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 34

## Totals

| metric | value |
|---|---|
| gmv | 3418.63 |
| deals_completed | 128 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 19.05 |
| deals_by_escrow | {'escrow-a': 110, 'escrow-b': 18} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 19.75 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 206 |
| needs_created | 67 |
| a2a_messages | 5866 |
| intents | 2 |
| forwards | 347 |
| blocks | 19 |
| subscriptions | 90 |
| honest_proposals | 516 |
| honest_acceptance | 0.7767 |
| reputation_vs_quality_spearman | 0.78 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5695 | 0.6464 | 0.0421 | 2.97 | 0.64 | 0.0 | 4.75 | 58.23 |
| base skills only | 12 | 0.5552 | 0.6133 | 0.0293 | 2.6 | 0.839 | 0.0 | 5.92 | 60.67 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 4, 'off-topic': 26, 'attention-budget': 52, 'unsafe': 122, 'too-expensive': 15}; base skills only: {'off-topic': 19, 'disliked-category': 3, 'not-shippable': 12, 'too-expensive': 3, 'attention-budget': 7, 'unsafe': 33}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.908 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.724 | 50.2 |
| subscribers | 8 | 0.765 | 26.4 |
| private | 3 | 0.8 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 4 / 2 / 2 / 0 | 0 | 0 | 0 | 1.0 | 23 | 33 | 1042 |
| 1 | 10 | 7 / 2 / 1 / 0 | 0 | 0 | 0 | 0.88 | 50 | 39 | 488 |
| 2 | 14 | 5 / 5 / 4 / 0 | 0 | 0 | 0 | 0.8077 | 52 | 48 | 559 |
| 3 | 16 | 13 / 0 / 3 / 0 | 0 | 0 | 0 | 0.7419 | 63 | 24 | 541 |
| 4 | 16 | 9 / 6 / 1 / 0 | 0 | 0 | 0 | 0.8033 | 61 | 24 | 608 |
| 5 | 12 | 8 / 2 / 2 / 0 | 0 | 0 | 0 | 0.7049 | 61 | 24 | 487 |
| 6 | 4 | 0 / 2 / 2 / 0 | 0 | 0 | 0 | 0.5714 | 7 | 24 | 240 |
| 7 | 3 | 1 / 1 / 1 / 0 | 0 | 0 | 0 | 0.7778 | 9 | 25 | 205 |
| 8 | 6 | 0 / 4 / 2 / 0 | 0 | 0 | 0 | 1.0 | 6 | 25 | 242 |
| 9 | 18 | 12 / 3 / 3 / 0 | 0 | 0 | 0 | 0.7937 | 63 | 24 | 560 |
| 10 | 9 | 6 / 1 / 2 / 0 | 0 | 0 | 0 | 0.7424 | 66 | 24 | 444 |
| 11 | 12 | 6 / 6 / 0 / 0 | 0 | 0 | 0 | 0.6727 | 55 | 24 | 450 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ridgeline | maker | physical | True | 0.847 | 68 | 0.791 | 0 | 35 | 0 | 1417.64 | 0 | 1.0 | - |
| loomworks | maker | physical | True | 0.907 | 27 | 0.923 | 0 | 13 | 0 | 460.46 | 0 | 0.58 | - |
| pagehouse | maker | physical | True | 0.892 | 65 | 0.8 | 0 | 24 | 0 | 458.99 | 0 | 0.78 | - |
| voltmart | maker | physical | True | 0.669 | 9 | 0.9 | 0 | 5 | 0 | 371.05 | 1 | 0.344 | - |
| hearth | maker | physical | True | 0.733 | 37 | 0.811 | 0 | 13 | 0 | 322.35 | 0 | 0.562 | - |
| beanery | maker | physical | True | 0.742 | 39 | 0.897 | 0 | 12 | 0 | 238.45 | 0 | 0.487 | - |
| brandz-outlet | maker | physical | False | 0.05 | 338 | 0.06 | 15 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.782 | 83 | 0.759 | 0 | 11 | 0 | 40.26 | 0 | 0.556 | - |
| macro-desk | media | information | True | 0.748 | 63 | 0.714 | 0 | 7 | 0 | 39.91 | 0 | 0.385 | - |
| pitchside | media | information | True | 0.883 | 41 | 0.634 | 0 | 7 | 0 | 26.41 | 0 | 0.417 | - |
| wok-and-whisk | media | information | True | 0.746 | 31 | 0.935 | 0 | 1 | 0 | 4.31 | 0 | 0.151 | - |
| inference-weekly | media | information | True | 0.653 | 53 | 0.642 | 0 | 0 | 0 | 0 | 0 | 0.163 | - |
| alpha-leaks | media | information | False | 0.25 | 52 | 0.558 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |

## Sample decisions (with the reasons agents recorded)

- `accept` rates outlook: principal's interest in 'markets' is 0.88; utility 0.80; recommended by a friend
- `accept` [report] commodities note: principal's interest in 'markets' is 0.88; utility 0.63
- `accept` FX weekly: principal's interest in 'markets' is 0.78; utility 0.72; recommended by a friend
- `accept` CRISPR explainer: free and matches need 'need a good read on fusion progress recap (science)' (fit 0.70)
- `accept` match analysis: principal's interest in 'sports' is 0.49; utility 0.46; recommended by a friend
- `accept` training science: principal's interest in 'sports' is 0.49; utility 0.46; recommended by a friend
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` single-origin beans: relevant, but attention for this tick is used up
- `reject` [report] notes on LLM inference costs: relevant, but attention for this tick is used up
- `accept` CRISPR explainer: free and matches need 'need a good read on exoplanet roundup (science)' (fit 0.70)
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.94; utility 0.89
- `accept` FX weekly: principal's interest in 'markets' is 0.33; utility 0.30; recommended by a friend
