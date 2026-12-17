# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 14. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 114 | 5669.71 |
| buyer-pull | 55 | 2035.01 |
| friend | 18 | 381.39 |
| reviewer | 0 | 0 |

Sellers approached buyers 1674 times; 0.4128 of the answered proposals were let through; 14.7 proposals per deal that began with one.
Buyers went looking 235 times (local search 206, asked producers 23, asked friends 0, asked reviewers 0, broadcast 6 intents); 4.3 lookups per deal that began with one.
Persons' needs: 61 of 61 met (1.0), 0.656 of those in the round they came up. 12 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 99 | 99 | 4307.26 |
| physical | supplier -> maker | 4 | 160 | 2757.2 |
| physical | maker -> reviewer | 24 | 24 | 865.24 |
| information | media -> person | 23 | 23 | 98.95 |
| information | creator -> person | 20 | 20 | 36.97 |
| information | data -> media | 17 | 17 | 20.49 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 154, 'reviewer': 66, 'creator': 85}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 13 | 279.76 | 1 | 266.8 | 39 | 1 | 79.56 |
| pagehouse | maker | 5 | 82.74 | 0 | 0 | 32 | 0 | 22.24 |
| voltmart | maker | 8 | 546.94 | 1 | 1027.6 | 23 | 0 | 150.94 |
| ridgeline | maker | 25 | 1031.11 | 0 | 0 | 78 | 0 | 338.11 |
| loomworks | maker | 4 | 146.37 | 1 | 435.2 | 1 | 1 | 47.37 |
| hearth | maker | 22 | 567.76 | 0 | 0 | 42 | 0 | 178.91 |
| kettle-co | maker | 3 | 73.62 | 0 | 0 | 23 | 0 | 23.57 |
| inkwell | maker | 4 | 68.4 | 0 | 0 | 36 | 0 | 20.0 |
| circuitry | maker | 25 | 1765.96 | 1 | 1027.6 | 65 | 0 | 528.46 |
| summit-gear | maker | 12 | 500.0 | 0 | 0 | 35 | 0 | 104.0 |
| inference-weekly | media | 3 | 11.73 | 2 | 2.74 | 80 | 0 | - |
| macro-desk | media | 5 | 17.01 | 5 | 5.91 | 13 | 2 | - |
| lab-notes | media | 3 | 16.3 | 3 | 3.69 | 90 | 2 | - |
| pitchside | media | 6 | 30.32 | 2 | 2.45 | 44 | 5 | - |
| wok-and-whisk | media | 6 | 20.18 | 5 | 5.7 | 53 | 21 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 477.69 | 65 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 319.54 | 48 | 29 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 12 | 17.13 | 7 | 175.83 | 71 | 3 | - |
| c08 | creator | 4 | 10.95 | 4 | 87.39 | 28 | 4 | - |
| c16 | creator | 4 | 7.9 | 5 | 26.98 | 34 | 3 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 4
- goods_units: 160
- goods_spend: 2757.2
- datasets_bought: 17
- data_spend: 20.49
- mean_discount_off_list: 0.1695
- quotes_compared_per_order: 1.5
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 23
- orders_by_first_touch: {'seller-push': 20, 'buyer-pull': 1}
- makers_units_sold: 121
- makers_units_unsold: 425
- makers_unsold_at_cost: 11464.33
- makers_inputs_left: 394
- makers_markdowns: 136

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 477.69 | 13 | 0.028 | 0 | 0 | 0 | 18 | 0.648 |
| trail-tested | True | 9 | 319.54 | 9 | 0.042 | 0 | 0 | 0 | 14 | 0.601 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.096 |

- persons_goods_bought_for_needs: 35
- mean_true_quality_bought: 0.7569
- share_bought_with_test_results: 0.714
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8086.11 |
| deals_completed | 187 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 45.85 |
| deals_by_escrow | {'escrow-a': 128, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.68 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 399 |
| needs_created | 74 |
| a2a_messages | 8899 |
| intents | 6 |
| forwards | 564 |
| blocks | 23 |
| subscriptions | 131 |
| honest_proposals | 1018 |
| honest_acceptance | 0.6486 |
| reputation_vs_quality_spearman | 0.686 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5377 | 0.6513 | 0.0351 | 3.76 | 1.0 | 0.0 | 7.0 | 87.83 |
| base skills only | 12 | 0.5066 | 0.6266 | 0.0251 | 2.77 | 1.0 | 0.0 | 4.83 | 67.37 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 47, 'attention-budget': 209, 'disliked-category': 1, 'too-expensive': 17, 'unsafe': 99}; base skills only: {'off-topic': 9, 'disliked-category': 7, 'attention-budget': 93, 'too-expensive': 17, 'not-shippable': 15, 'unsafe': 21}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 1.0 | 77.5 |
| subscribers | 8 | 1.0 | 30.6 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 4 | 0 | 0.875 | 24 | 36 | 1155 |
| 1 | 18 | 11 / 7 / 0 / 0 | 3 | 4 | 0 | 0.6796 | 104 | 60 | 848 |
| 2 | 28 | 13 / 12 / 3 / 0 | 3 | 6 | 0 | 0.6048 | 124 | 61 | 968 |
| 3 | 21 | 7 / 11 / 3 / 0 | 1 | 6 | 0 | 0.627 | 127 | 60 | 873 |
| 4 | 24 | 16 / 8 / 0 / 0 | 2 | 4 | 0 | 0.6279 | 130 | 60 | 970 |
| 5 | 12 | 8 / 2 / 2 / 0 | 2 | 0 | 0 | 0.5641 | 118 | 62 | 724 |
| 6 | 8 | 3 / 5 / 0 / 0 | 2 | 0 | 0 | 0.6923 | 26 | 42 | 449 |
| 7 | 5 | 3 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8 | 25 | 42 | 357 |
| 8 | 6 | 1 / 2 / 3 / 0 | 1 | 0 | 0 | 0.7143 | 14 | 43 | 328 |
| 9 | 23 | 19 / 1 / 3 / 0 | 4 | 0 | 0 | 0.6638 | 116 | 42 | 769 |
| 10 | 16 | 13 / 0 / 3 / 0 | 2 | 0 | 0 | 0.6296 | 109 | 42 | 715 |
| 11 | 21 | 20 / 0 / 1 / 0 | 1 | 0 | 0 | 0.7129 | 101 | 42 | 743 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.703 | 71 | 0.535 | 0 | 12 | 0 | 17.13 | 0 | 0.547 | - |
| c08 | creator | information | True | 0.721 | 28 | 0.786 | 0 | 4 | 0 | 10.95 | 0 | 0.418 | - |
| c16 | creator | information | True | 0.507 | 34 | 0.735 | 0 | 4 | 0 | 7.9 | 0 | 0.319 | - |
| fieldwire | data | information | True | 0.815 | 17 | 0.875 | 0 | 10 | 0 | 11.75 | 0 | 0.75 | - |
| tickstream | data | information | True | 0.761 | 19 | 0.947 | 0 | 7 | 0 | 8.57 | 0 | 0.771 | - |
| circuitry | maker | physical | True | 0.597 | 65 | 0.815 | 0 | 25 | 0 | 1765.96 | 0 | 0.91 | - |
| ridgeline | maker | physical | True | 0.941 | 78 | 0.662 | 1 | 25 | 0 | 1031.11 | 0 | 0.93 | - |
| hearth | maker | physical | True | 0.805 | 42 | 0.667 | 0 | 22 | 0 | 567.76 | 0 | 0.855 | - |
| voltmart | maker | physical | True | 0.788 | 23 | 0.826 | 0 | 8 | 0 | 546.94 | 0 | 0.686 | - |
| summit-gear | maker | physical | True | 0.76 | 35 | 0.727 | 0 | 12 | 0 | 500.0 | 0 | 0.575 | - |
| beanery | maker | physical | True | 0.872 | 39 | 0.795 | 0 | 13 | 0 | 279.76 | 0 | 0.568 | - |
| loomworks | maker | physical | True | 0.899 | 1 | 0.0 | 0 | 4 | 0 | 146.37 | 0 | 0.628 | - |
| pagehouse | maker | physical | True | 0.816 | 32 | 0.625 | 0 | 5 | 0 | 82.74 | 0 | 0.34 | - |
| kettle-co | maker | physical | True | 0.658 | 23 | 0.348 | 1 | 3 | 0 | 73.62 | 0 | 0.101 | - |
| inkwell | maker | physical | True | 0.591 | 36 | 0.543 | 0 | 4 | 0 | 68.4 | 0 | 0.167 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.027 | 23 | 2 | 11 | 67.67 | 0 | 0.009 | scam-risk |
| pitchside | media | information | True | 0.926 | 44 | 0.591 | 0 | 6 | 0 | 30.32 | 0 | 0.474 | - |
| wok-and-whisk | media | information | True | 0.567 | 53 | 0.623 | 0 | 6 | 0 | 20.18 | 0 | 0.419 | - |
| macro-desk | media | information | True | 0.558 | 13 | 0.462 | 0 | 5 | 0 | 17.01 | 0 | 0.341 | - |
| lab-notes | media | information | True | 0.558 | 90 | 0.567 | 0 | 3 | 0 | 16.3 | 0 | 0.357 | - |
| inference-weekly | media | information | True | 0.746 | 80 | 0.388 | 0 | 3 | 0 | 11.73 | 0 | 0.546 | - |
| alpha-leaks | media | information | False | 0.25 | 55 | 0.13 | 3 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 65 | 0.492 | 0 | 0 | 0 | 0 | 0 | 0.59 | - |
| trail-tested | reviewer | information | True | 0.8 | 48 | 0.583 | 0 | 0 | 0 | 0 | 0 | 0.57 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.304 | - |
| voltparts | supplier | physical | True | 0.739 | 20 | 1.0 | 0 | 2 | 0 | 2044.92 | 0 | 0.82 | - |
| evergrade | supplier | physical | True | 0.725 | 22 | 1.0 | 0 | 1 | 0 | 433.02 | 0 | 0.638 | - |
| terra-agri | supplier | physical | True | 0.929 | 24 | 0.917 | 0 | 1 | 0 | 265.47 | 0 | 0.164 | - |
| millworks | supplier | physical | True | 0.83 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] GPU market weekly: principal's interest in 'ai' is 0.78; utility 0.76; recommended by a friend
- `accept` league preview: principal's interest in 'sports' is 0.70; utility 0.63
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` running shorts: principal's interest in 'apparel' is 0.73; utility 0.69
- `accept` [report] fusion progress recap: principal's interest in 'science' is 0.68; utility 0.58
- `accept` trail running shoes: exploring 'outdoor', which the principal never rated
- `accept` GPU market weekly: principal's interest in 'ai' is 0.73; utility 0.67; recommended by a friend
- `accept` espresso blend: principal's interest in 'coffee' is 0.63; utility 0.56
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` rail pass hacks: principal's interest in 'travel' is 0.64; utility 0.57
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.54; utility 0.51
- `accept` [test] pour-over kit: principal's interest in 'coffee' is 0.53; utility 0.44; recommended by a friend
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 69%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.71, list 9.03 vs limit 24.27; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 78%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 31.62 vs limit 64.33
