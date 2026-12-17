# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 14. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 112 | 4709.3 |
| buyer-pull | 53 | 1809.61 |
| friend | 14 | 274.79 |
| reviewer | 10 | 302.36 |

Sellers approached buyers 1663 times; 0.4104 of the answered proposals were let through; 14.8 proposals per deal that began with one.
Buyers went looking 261 times (local search 207, asked producers 17, asked friends 0, asked reviewers 33, broadcast 4 intents); 4.9 lookups per deal that began with one.
Persons' needs: 56 of 61 met (0.918), 0.786 of those in the round they came up. 12 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 94 | 94 | 3585.36 |
| physical | supplier -> maker | 4 | 160 | 2460.8 |
| physical | maker -> reviewer | 24 | 24 | 863.38 |
| information | media -> person | 34 | 34 | 142.0 |
| information | data -> media | 25 | 25 | 30.55 |
| information | creator -> person | 8 | 8 | 13.97 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 34, 'media': 173, 'reviewer': 68, 'creator': 78}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 14 | 293.51 | 1 | 282.4 | 42 | 0 | 77.91 |
| pagehouse | maker | 11 | 177.88 | 0 | 0 | 35 | 0 | 44.78 |
| voltmart | maker | 12 | 775.84 | 1 | 1027.6 | 17 | 0 | 181.84 |
| ridgeline | maker | 23 | 973.54 | 1 | 719.6 | 62 | 0 | 297.04 |
| loomworks | maker | 1 | 34.54 | 1 | 431.2 | 1 | 1 | 9.79 |
| hearth | maker | 16 | 391.37 | 0 | 0 | 41 | 0 | 114.17 |
| kettle-co | maker | 5 | 128.07 | 0 | 0 | 23 | 0 | 43.37 |
| inkwell | maker | 8 | 143.34 | 0 | 0 | 39 | 0 | 46.54 |
| circuitry | maker | 14 | 880.84 | 0 | 0 | 61 | 0 | 187.84 |
| summit-gear | maker | 12 | 533.73 | 0 | 0 | 47 | 0 | 137.73 |
| inference-weekly | media | 7 | 28.05 | 5 | 7.16 | 84 | 2 | - |
| macro-desk | media | 8 | 27.6 | 5 | 5.8 | 13 | 3 | - |
| lab-notes | media | 3 | 15.21 | 4 | 4.66 | 81 | 2 | - |
| pitchside | media | 6 | 30.32 | 3 | 3.77 | 44 | 2 | - |
| wok-and-whisk | media | 10 | 36.69 | 8 | 9.16 | 47 | 9 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 474.49 | 70 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 320.88 | 52 | 30 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 4 | 5.81 | 8 | 290.12 | 66 | 6 | - |
| c08 | creator | 1 | 2.26 | 10 | 206.36 | 26 | 6 | - |
| c16 | creator | 3 | 5.66 | 4 | 23.84 | 34 | 3 | - |

## Supply chain (derived demand)

- input_orders: 29
- goods_lots: 4
- goods_units: 160
- goods_spend: 2460.8
- datasets_bought: 25
- data_spend: 30.55
- mean_discount_off_list: 0.1779
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 29
- orders_by_first_touch: {'seller-push': 28, 'buyer-pull': 1}
- makers_units_sold: 116
- makers_units_unsold: 417
- makers_unsold_at_cost: 11621.6
- makers_inputs_left: 407
- makers_markdowns: 139

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 474.49 | 13 | 0.028 | 33 | 9.87 | 8 | 18 | 0.658 |
| trail-tested | True | 9 | 320.88 | 9 | 0.042 | 30 | 5.78 | 6 | 14 | 0.606 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.097 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.8049
- share_bought_with_test_results: 0.8
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 12
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 7096.06 |
| deals_completed | 189 |
| deals_refunded | 15 |
| platform_fee | 0.0 |
| escrow_fees | 39.54 |
| deals_by_escrow | {'escrow-a': 132, 'escrow-b': 57} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 25.8 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 401 |
| needs_created | 71 |
| a2a_messages | 8761 |
| intents | 4 |
| forwards | 515 |
| blocks | 27 |
| subscriptions | 120 |
| honest_proposals | 1002 |
| honest_acceptance | 0.6441 |
| reputation_vs_quality_spearman | 0.828 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5229 | 0.6386 | 0.0431 | 3.71 | 0.912 | 0.0 | 6.92 | 99.99 |
| base skills only | 12 | 0.4809 | 0.6308 | 0.0256 | 2.71 | 0.926 | 0.0 | 4.42 | 47.55 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 35, 'attention-budget': 229, 'disliked-category': 1, 'too-expensive': 14, 'unsafe': 115}; base skills only: {'off-topic': 10, 'disliked-category': 7, 'attention-budget': 95, 'too-expensive': 19, 'not-shippable': 6, 'unsafe': 32}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.893 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.935 | 76.8 |
| subscribers | 8 | 0.87 | 30.5 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 4 | 0 | 0.875 | 24 | 36 | 1159 |
| 1 | 17 | 10 / 7 / 0 / 0 | 3 | 4 | 0 | 0.6827 | 104 | 60 | 833 |
| 2 | 25 | 10 / 12 / 3 / 0 | 3 | 6 | 0 | 0.624 | 125 | 60 | 907 |
| 3 | 17 | 8 / 7 / 1 / 1 | 1 | 6 | 0 | 0.6032 | 126 | 62 | 816 |
| 4 | 34 | 21 / 9 / 2 / 2 | 3 | 4 | 0 | 0.6063 | 126 | 60 | 1079 |
| 5 | 14 | 12 / 0 / 1 / 1 | 2 | 0 | 0 | 0.5952 | 126 | 61 | 761 |
| 6 | 13 | 7 / 3 / 2 / 1 | 5 | 0 | 0 | 0.7857 | 28 | 42 | 497 |
| 7 | 10 | 4 / 2 / 1 / 3 | 3 | 0 | 0 | 0.8235 | 17 | 43 | 386 |
| 8 | 6 | 1 / 2 / 1 / 2 | 1 | 0 | 0 | 0.7273 | 11 | 42 | 311 |
| 9 | 19 | 15 / 3 / 1 / 0 | 3 | 0 | 0 | 0.6018 | 113 | 42 | 709 |
| 10 | 13 | 11 / 0 / 2 / 0 | 2 | 0 | 0 | 0.6535 | 101 | 42 | 621 |
| 11 | 16 | 13 / 3 / 0 / 0 | 3 | 0 | 0 | 0.6931 | 101 | 42 | 682 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.703 | 66 | 0.5 | 0 | 4 | 0 | 5.81 | 0 | 0.549 | - |
| c16 | creator | information | True | 0.507 | 34 | 0.676 | 0 | 3 | 0 | 5.66 | 0 | 0.265 | - |
| c08 | creator | information | True | 0.721 | 26 | 0.846 | 0 | 1 | 0 | 2.26 | 0 | 0.494 | - |
| fieldwire | data | information | True | 0.815 | 16 | 0.941 | 0 | 16 | 0 | 18.7 | 0 | 0.841 | - |
| tickstream | data | information | True | 0.761 | 19 | 0.947 | 0 | 9 | 0 | 11.6 | 0 | 0.765 | - |
| ridgeline | maker | physical | True | 0.941 | 62 | 0.613 | 0 | 23 | 0 | 973.54 | 0 | 1.0 | - |
| circuitry | maker | physical | True | 0.597 | 61 | 0.754 | 0 | 14 | 0 | 880.84 | 0 | 0.559 | - |
| voltmart | maker | physical | True | 0.788 | 17 | 0.765 | 0 | 12 | 0 | 775.84 | 0 | 0.844 | - |
| summit-gear | maker | physical | True | 0.76 | 47 | 0.617 | 0 | 12 | 0 | 533.73 | 0 | 0.646 | - |
| hearth | maker | physical | True | 0.805 | 41 | 0.488 | 1 | 16 | 0 | 391.37 | 0 | 0.795 | - |
| beanery | maker | physical | True | 0.872 | 42 | 0.69 | 1 | 14 | 0 | 293.51 | 0 | 0.81 | - |
| pagehouse | maker | physical | True | 0.816 | 35 | 0.657 | 0 | 11 | 0 | 177.88 | 0 | 0.587 | - |
| inkwell | maker | physical | True | 0.591 | 39 | 0.615 | 0 | 8 | 0 | 143.34 | 0 | 0.36 | - |
| kettle-co | maker | physical | True | 0.658 | 23 | 0.435 | 1 | 5 | 0 | 128.07 | 0 | 0.321 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.026 | 22 | 2 | 10 | 67.67 | 0 | 0.011 | scam-risk |
| loomworks | maker | physical | True | 0.899 | 1 | 0.0 | 0 | 1 | 0 | 34.54 | 0 | 0.553 | - |
| wok-and-whisk | media | information | True | 0.567 | 47 | 0.745 | 0 | 10 | 0 | 36.69 | 0 | 0.506 | - |
| pitchside | media | information | True | 0.926 | 44 | 0.568 | 0 | 6 | 0 | 30.32 | 0 | 0.526 | - |
| inference-weekly | media | information | True | 0.746 | 84 | 0.536 | 0 | 7 | 0 | 28.05 | 0 | 0.538 | - |
| macro-desk | media | information | True | 0.558 | 13 | 0.462 | 0 | 8 | 0 | 27.6 | 0 | 0.308 | - |
| lab-notes | media | information | True | 0.558 | 81 | 0.605 | 0 | 3 | 0 | 15.21 | 0 | 0.394 | - |
| alpha-leaks | media | information | False | 0.25 | 60 | 0.22 | 6 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 70 | 0.443 | 0 | 0 | 0 | 0 | 0 | 0.628 | - |
| trail-tested | reviewer | information | True | 0.8 | 52 | 0.596 | 0 | 0 | 0 | 0 | 0 | 0.568 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.306 | - |
| voltparts | supplier | physical | True | 0.739 | 20 | 1.0 | 0 | 1 | 0 | 1022.46 | 0 | 0.451 | - |
| millworks | supplier | physical | True | 0.83 | 16 | 1.0 | 0 | 1 | 0 | 716 | 0 | 0.161 | - |
| evergrade | supplier | physical | True | 0.725 | 22 | 1.0 | 0 | 1 | 0 | 429.04 | 0 | 0.585 | - |
| terra-agri | supplier | physical | True | 0.929 | 24 | 0.917 | 0 | 1 | 0 | 280.99 | 0 | 0.799 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` training science: principal's interest in 'sports' is 0.56; utility 0.55; recommended by a friend
- `accept` [report] training science: principal's interest in 'sports' is 0.56; utility 0.34
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` economics primer: principal's interest in 'books' is 0.57; utility 0.52; recommended by a friend
- `accept` history of computing: exploring 'books', which the principal never rated
- `reject` exoplanet roundup: relevant, but attention for this tick is used up
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.76; utility 0.70; recommended by a friend
- `accept` espresso blend: principal's interest in 'coffee' is 0.74; utility 0.69
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `reject` cast iron pan: relevant, but attention for this tick is used up
- `reject` [report] RL fine-tuning tricks: relevant, but attention for this tick is used up
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 57%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 8.64 vs limit 19.97
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 31.62 vs limit 66.93
