# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 13. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 71 | 2430.5 |
| friend | 9 | 98.61 |
| reviewer | 25 | 662.45 |

Sellers approached buyers 11 times; 0.0 of the answered proposals were let through; 11.0 proposals per deal that began with one.
Buyers went looking 267 times (local search 215, asked producers 16, asked friends 0, asked reviewers 32, broadcast 4 intents); 3.8 lookups per deal that began with one.
Persons' needs: 54 of 60 met (0.9), 0.907 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 38 | 38 | 1108.01 |
| physical | supplier -> maker | 2 | 80 | 1025.6 |
| physical | maker -> reviewer | 24 | 24 | 959.58 |
| information | media -> person | 10 | 10 | 45.31 |
| information | creator -> person | 10 | 10 | 27.69 |
| information | data -> media | 21 | 21 | 25.37 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 143.04 | 0 | 0 | 0 | 0 | 35.24 |
| pagehouse | maker | 4 | 71.0 | 0 | 0 | 0 | 0 | 22.6 |
| voltmart | maker | 2 | 164.08 | 0 | 0 | 2 | 0 | 65.08 |
| ridgeline | maker | 14 | 579.24 | 1 | 586.4 | 2 | 1 | 174.99 |
| loomworks | maker | 4 | 151.96 | 1 | 439.2 | 1 | 1 | 52.96 |
| hearth | maker | 2 | 54.62 | 0 | 0 | 0 | 0 | 19.97 |
| kettle-co | maker | 11 | 260.47 | 0 | 0 | 0 | 0 | 71.82 |
| inkwell | maker | 10 | 161.96 | 0 | 0 | 0 | 0 | 40.96 |
| circuitry | maker | 4 | 277.34 | 0 | 0 | 2 | 0 | 79.34 |
| summit-gear | maker | 2 | 98.82 | 0 | 0 | 0 | 0 | 32.82 |
| inference-weekly | media | 1 | 4.73 | 6 | 6.96 | 0 | 6 | - |
| macro-desk | media | 1 | 4.64 | 4 | 4.79 | 0 | 4 | - |
| lab-notes | media | 3 | 16.89 | 4 | 5.04 | 0 | 4 | - |
| pitchside | media | 3 | 8.98 | 4 | 5.0 | 0 | 4 | - |
| wok-and-whisk | media | 2 | 6.92 | 3 | 3.58 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 440.42 | 0 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 451.15 | 0 | 33 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 2 | 5.09 | 5 | 90.24 | 0 | 5 | - |
| c08 | creator | 7 | 20.15 | 3 | 74.26 | 0 | 10 | - |
| c16 | creator | 1 | 1.79 | 2 | 6.48 | 0 | 8 | - |

## Supply chain (derived demand)

- input_orders: 23
- goods_lots: 2
- goods_units: 80
- goods_spend: 1025.6
- datasets_bought: 21
- data_spend: 25.37
- mean_discount_off_list: 0.1536
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 23
- orders_by_first_touch: {'buyer-pull': 23}
- makers_units_sold: 60
- makers_units_unsold: 379
- makers_unsold_at_cost: 9596.95
- makers_inputs_left: 421
- makers_markdowns: 131

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 440.42 | 11 | 0.036 | 32 | 6.31 | 7 | 17 | 0.553 |
| trail-tested | True | 11 | 451.15 | 11 | 0.044 | 32 | 18.05 | 18 | 14 | 0.543 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.8059
- share_bought_with_test_results: 0.875
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 23
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 3191.56 |
| deals_completed | 105 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 16.59 |
| deals_by_escrow | {'escrow-a': 95, 'escrow-b': 10} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 29.95 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 369 |
| needs_created | 77 |
| a2a_messages | 4180 |
| intents | 4 |
| forwards | 164 |
| blocks | 2 |
| subscriptions | 48 |
| honest_proposals | 7 |
| honest_acceptance | 0.0 |
| reputation_vs_quality_spearman | 0.623 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4598 | 0.657 | 0.0174 | 1.19 | 0.852 | 0.0 | 2.58 | 25.54 |
| base skills only | 12 | 0.4914 | 0.6512 | 0.0093 | 1.49 | 0.939 | 0.0 | 2.25 | 17.16 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 14, 'off-topic': 14, 'attention-budget': 45, 'too-expensive': 9}; base skills only: {'not-shippable': 9, 'too-expensive': 6, 'unsafe': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.883 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.867 | 0.0 |
| subscribers | 8 | 0.909 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 0 / 6 / 0 / 0 | 0 | 6 | 0 | - | 0 | 0 | 1019 |
| 1 | 9 | 0 / 9 / 0 / 0 | 1 | 4 | 0 | - | 0 | 0 | 319 |
| 2 | 14 | 0 / 14 / 0 / 0 | 2 | 6 | 0 | - | 0 | 0 | 364 |
| 3 | 13 | 0 / 9 / 2 / 2 | 1 | 6 | 0 | - | 0 | 1 | 327 |
| 4 | 8 | 0 / 4 / 0 / 4 | 1 | 2 | 0 | 0.0 | 3 | 1 | 275 |
| 5 | 5 | 0 / 2 / 1 / 2 | 2 | 0 | 0 | 0.0 | 1 | 1 | 234 |
| 6 | 9 | 0 / 7 / 0 / 2 | 3 | 0 | 0 | 0.0 | 2 | 1 | 281 |
| 7 | 5 | 0 / 3 / 1 / 1 | 2 | 0 | 0 | 0.0 | 1 | 0 | 217 |
| 8 | 9 | 0 / 3 / 1 / 5 | 3 | 0 | 0 | - | 0 | 0 | 307 |
| 9 | 5 | 0 / 1 / 1 / 3 | 1 | 0 | 0 | - | 0 | 0 | 233 |
| 10 | 8 | 0 / 5 / 0 / 3 | 3 | 0 | 0 | - | 0 | 0 | 263 |
| 11 | 14 | 0 / 8 / 3 / 3 | 4 | 0 | 0 | - | 0 | 0 | 341 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.563 | 0 | - | 0 | 7 | 0 | 20.15 | 0 | 0.474 | - |
| c00 | creator | information | True | 0.823 | 0 | - | 0 | 2 | 0 | 5.09 | 0 | 0.475 | - |
| c16 | creator | information | True | 0.521 | 0 | - | 0 | 1 | 0 | 1.79 | 0 | 0.206 | - |
| tickstream | data | information | True | 0.65 | 0 | - | 0 | 12 | 0 | 14.2 | 0 | 0.696 | - |
| fieldwire | data | information | True | 0.904 | 0 | - | 0 | 9 | 0 | 10.96 | 0 | 0.663 | - |
| ridgeline | maker | physical | True | 0.722 | 2 | 0.0 | 0 | 14 | 0 | 579.24 | 0 | 0.895 | - |
| circuitry | maker | physical | True | 0.644 | 2 | 0.0 | 0 | 4 | 0 | 277.34 | 0 | 0.399 | - |
| kettle-co | maker | physical | True | 0.759 | 0 | - | 0 | 11 | 0 | 260.47 | 0 | 0.669 | - |
| voltmart | maker | physical | True | 0.644 | 2 | 0.0 | 0 | 2 | 0 | 164.08 | 0 | 0.137 | - |
| inkwell | maker | physical | True | 0.906 | 0 | - | 0 | 10 | 0 | 161.96 | 0 | 0.591 | - |
| loomworks | maker | physical | True | 0.878 | 1 | 0.0 | 0 | 4 | 0 | 151.96 | 0 | 0.703 | - |
| beanery | maker | physical | True | 0.66 | 0 | - | 0 | 7 | 0 | 143.04 | 0 | 0.594 | - |
| summit-gear | maker | physical | True | 0.722 | 0 | - | 0 | 2 | 0 | 98.82 | 0 | 0.124 | - |
| pagehouse | maker | physical | True | 0.93 | 0 | - | 0 | 4 | 0 | 71.0 | 0 | 0.445 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 7 | 67.67 | 0 | 0.019 | scam-risk |
| hearth | maker | physical | True | 0.726 | 0 | - | 0 | 2 | 0 | 54.62 | 0 | 0.234 | - |
| lab-notes | media | information | True | 0.839 | 0 | - | 0 | 3 | 0 | 16.89 | 0 | 0.484 | - |
| pitchside | media | information | True | 0.782 | 0 | - | 0 | 3 | 0 | 8.98 | 0 | 0.452 | - |
| wok-and-whisk | media | information | True | 0.623 | 0 | - | 0 | 2 | 0 | 6.92 | 0 | 0.339 | - |
| inference-weekly | media | information | True | 0.631 | 0 | - | 0 | 1 | 0 | 4.73 | 0 | 0.241 | - |
| macro-desk | media | information | True | 0.758 | 0 | - | 0 | 1 | 0 | 4.64 | 0 | 0.394 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 1 | 0 | 0 | 0.037 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.555 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.545 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.322 | - |
| millworks | supplier | physical | True | 0.679 | 0 | - | 0 | 2 | 0 | 1020.47 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.897 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.786 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.813 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `buy` sci-fi novel: best match for need 'need sci-fi novel (books)': fit 1.00, trust 0.75, list 17.24 vs limit 22.43, tested quality 0.72 from 2 report(s); also asking 1 other seller(s) for a price
- `accept` rates outlook: principal's interest in 'markets' is 0.80; utility 0.68; recommended by a friend; x_rank position 0
- `accept` merino t-shirt: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` wool socks: principal's interest in 'apparel' is 0.80; utility 0.67
- `accept` wool socks: principal's interest in 'apparel' is 0.80; utility 0.62
- `accept` exoplanet roundup: principal's interest in 'science' is 0.80; utility 0.68; recommended by a friend
- `accept` [report] Patagonia trek log: principal's interest in 'travel' is 0.91; utility 0.75
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.82; utility 0.69; recommended by a friend
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.82; utility 0.42; recommended by a friend
- `accept` ceramic mug set: exploring 'home', which the principal never rated
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.64; utility 0.59; recommended by a friend
- `accept` sci-fi novel: exploring 'books', which the principal never rated
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
