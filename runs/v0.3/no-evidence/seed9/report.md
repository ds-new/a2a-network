# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 102 | 6484.27 |
| buyer-pull | 59 | 2100.05 |
| friend | 10 | 255.84 |
| reviewer | 0 | 0 |

Sellers approached buyers 1536 times; 0.4349 of the answered proposals were let through; 15.1 proposals per deal that began with one.
Buyers went looking 245 times (local search 217, asked producers 23, asked friends 0, asked reviewers 0, broadcast 5 intents); 4.2 lookups per deal that began with one.
Persons' needs: 47 of 49 met (0.959), 0.702 of those in the round they came up. 12 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 100 | 100 | 4161.4 |
| physical | supplier -> maker | 6 | 240 | 3754.0 |
| physical | maker -> reviewer | 21 | 21 | 809.13 |
| information | media -> person | 22 | 22 | 83.0 |
| information | data -> media | 14 | 14 | 17.69 |
| information | creator -> person | 8 | 8 | 14.94 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 168, 'reviewer': 66, 'creator': 65}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 11 | 246.17 | 1 | 281.6 | 18 | 1 | 76.77 |
| pagehouse | maker | 6 | 111.22 | 0 | 0 | 27 | 0 | 38.62 |
| voltmart | maker | 2 | 157.84 | 1 | 1080 | 13 | 0 | 58.84 |
| ridgeline | maker | 17 | 671.34 | 1 | 428.8 | 33 | 1 | 209.34 |
| loomworks | maker | 17 | 664.78 | 1 | 426.8 | 70 | 1 | 244.03 |
| hearth | maker | 9 | 229.08 | 0 | 0 | 19 | 0 | 59.68 |
| kettle-co | maker | 10 | 276.64 | 0 | 0 | 15 | 0 | 91.84 |
| inkwell | maker | 5 | 82.22 | 0 | 0 | 24 | 0 | 21.72 |
| circuitry | maker | 16 | 1147.02 | 1 | 931.6 | 58 | 0 | 355.02 |
| summit-gear | maker | 26 | 1283.4 | 1 | 605.2 | 50 | 1 | 425.4 |
| inference-weekly | media | 0 | 0 | 3 | 3.81 | 8 | 3 | - |
| macro-desk | media | 13 | 42.33 | 5 | 6.23 | 67 | 4 | - |
| lab-notes | media | 3 | 15.72 | 2 | 2.48 | 44 | 2 | - |
| pitchside | media | 1 | 2.86 | 2 | 2.55 | 63 | 15 | - |
| wok-and-whisk | media | 5 | 19.64 | 2 | 2.62 | 56 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 366.31 | 45 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 374.81 | 66 | 33 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 15 | 2 | - |
| c00 | creator | 2 | 4.32 | 3 | 104.48 | 63 | 6 | - |
| c08 | creator | 6 | 10.54 | 8 | 293.48 | 37 | 8 | - |
| c16 | creator | 0 | 0 | 6 | 265.33 | 0 | 2 | - |

## Supply chain (derived demand)

- input_orders: 20
- goods_lots: 6
- goods_units: 240
- goods_spend: 3754.0
- datasets_bought: 14
- data_spend: 17.69
- mean_discount_off_list: 0.1674
- quotes_compared_per_order: 1.83
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 21
- orders_by_first_touch: {'seller-push': 19, 'buyer-pull': 1}
- makers_units_sold: 119
- makers_units_unsold: 446
- makers_unsold_at_cost: 11471.11
- makers_inputs_left: 455
- makers_markdowns: 120

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 366.31 | 9 | 0.03 | 0 | 0 | 0 | 23 | 0.652 |
| trail-tested | True | 10 | 374.81 | 10 | 0.034 | 0 | 0 | 0 | 17 | 0.643 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.773
- share_bought_with_test_results: 0.806
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8840.16 |
| deals_completed | 171 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 47.92 |
| deals_by_escrow | {'escrow-a': 136, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 6.67 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 362 |
| needs_created | 60 |
| a2a_messages | 8364 |
| intents | 5 |
| forwards | 414 |
| blocks | 23 |
| subscriptions | 110 |
| honest_proposals | 892 |
| honest_acceptance | 0.7007 |
| reputation_vs_quality_spearman | 0.297 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5391 | 0.6303 | 0.0555 | 3.62 | 1.0 | 0.0 | 6.42 | 88.94 |
| base skills only | 12 | 0.5568 | 0.6293 | 0.0218 | 2.23 | 0.905 | 0.0 | 4.42 | 55.35 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 31, 'too-expensive': 15, 'attention-budget': 191, 'unsafe': 113, 'blocked': 1}; base skills only: {'off-topic': 7, 'disliked-category': 10, 'attention-budget': 28, 'not-shippable': 28, 'unsafe': 34, 'too-expensive': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.883 after learning vs 0.881 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.966 | 67.9 |
| subscribers | 8 | 1.0 | 29.1 |
| private | 3 | 0.857 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 7 / 0 / 0 | 0 | 6 | 0 | 1.0 | 17 | 36 | 1147 |
| 1 | 11 | 4 / 7 / 0 / 0 | 1 | 4 | 0 | 0.5833 | 113 | 60 | 800 |
| 2 | 26 | 14 / 12 / 0 / 0 | 1 | 6 | 0 | 0.6701 | 99 | 59 | 892 |
| 3 | 24 | 15 / 8 / 1 / 0 | 3 | 5 | 0 | 0.6373 | 104 | 61 | 916 |
| 4 | 11 | 7 / 4 / 0 / 0 | 1 | 0 | 0 | 0.5648 | 108 | 52 | 678 |
| 5 | 13 | 9 / 3 / 1 / 0 | 2 | 0 | 0 | 0.75 | 96 | 55 | 694 |
| 6 | 13 | 5 / 7 / 1 / 0 | 3 | 0 | 1 | 0.8889 | 18 | 49 | 476 |
| 7 | 12 | 7 / 1 / 4 / 0 | 3 | 0 | 1 | 0.7059 | 17 | 41 | 387 |
| 8 | 10 | 7 / 3 / 0 / 0 | 3 | 0 | 0 | 0.7619 | 21 | 42 | 357 |
| 9 | 16 | 14 / 1 / 1 / 0 | 3 | 0 | 0 | 0.7692 | 104 | 41 | 668 |
| 10 | 14 | 10 / 4 / 0 / 0 | 0 | 0 | 0 | 0.7551 | 99 | 41 | 658 |
| 11 | 13 | 9 / 2 / 2 / 0 | 0 | 0 | 0 | 0.8021 | 96 | 55 | 691 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.559 | 37 | 0.649 | 0 | 6 | 0 | 10.54 | 0 | 0.372 | - |
| c00 | creator | information | True | 0.614 | 63 | 0.651 | 0 | 2 | 0 | 4.32 | 0 | 0.34 | - |
| c16 | creator | information | True | 0.611 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.264 | - |
| fieldwire | data | information | True | 0.801 | 17 | 0.882 | 0 | 8 | 0 | 10.09 | 0 | 0.689 | - |
| tickstream | data | information | True | 0.614 | 20 | 0.947 | 0 | 6 | 0 | 7.46 | 0 | 0.504 | - |
| summit-gear | maker | physical | True | 0.709 | 50 | 0.92 | 0 | 26 | 0 | 1283.4 | 0 | 0.705 | - |
| circuitry | maker | physical | True | 0.779 | 58 | 0.69 | 1 | 16 | 0 | 1147.02 | 0 | 0.709 | - |
| ridgeline | maker | physical | True | 0.915 | 33 | 0.774 | 0 | 17 | 0 | 671.34 | 0 | 0.671 | - |
| loomworks | maker | physical | True | 0.905 | 70 | 0.785 | 0 | 17 | 0 | 664.78 | 0 | 0.74 | - |
| kettle-co | maker | physical | True | 0.598 | 15 | 1.0 | 0 | 10 | 0 | 276.64 | 0 | 0.455 | - |
| beanery | maker | physical | True | 0.594 | 18 | 0.833 | 0 | 11 | 0 | 246.17 | 0 | 0.479 | - |
| hearth | maker | physical | True | 0.606 | 19 | 0.684 | 0 | 9 | 0 | 229.08 | 0 | 0.34 | - |
| voltmart | maker | physical | True | 0.82 | 13 | 0.615 | 0 | 2 | 0 | 157.84 | 0 | 0.48 | - |
| pagehouse | maker | physical | True | 0.825 | 27 | 0.481 | 1 | 6 | 0 | 111.22 | 0 | 0.335 | - |
| inkwell | maker | physical | True | 0.907 | 24 | 0.565 | 0 | 5 | 0 | 82.22 | 0 | 0.312 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 20 | 2 | 11 | 67.67 | 0 | 0.007 | scam-risk |
| macro-desk | media | information | True | 0.844 | 67 | 0.657 | 0 | 13 | 0 | 42.33 | 0 | 0.51 | - |
| wok-and-whisk | media | information | True | 0.702 | 56 | 0.714 | 0 | 5 | 0 | 19.64 | 0 | 0.324 | - |
| lab-notes | media | information | True | 0.897 | 44 | 0.568 | 0 | 3 | 0 | 15.72 | 0 | 0.359 | - |
| pitchside | media | information | True | 0.731 | 63 | 0.524 | 0 | 1 | 0 | 2.86 | 0 | 0.29 | - |
| inference-weekly | media | information | True | 0.93 | 8 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.059 | - |
| alpha-leaks | media | information | False | 0.25 | 37 | 0.486 | 3 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 45 | 0.422 | 0 | 0 | 0 | 0 | 0 | 0.379 | - |
| trail-tested | reviewer | information | True | 0.8 | 66 | 0.545 | 0 | 0 | 0 | 0 | 0 | 0.419 | - |
| deal-radar | reviewer | information | False | 0.1 | 15 | 0.733 | 0 | 0 | 0 | 0 | 0 | 0.197 | - |
| voltparts | supplier | physical | True | 0.614 | 18 | 0.944 | 0 | 2 | 0 | 2001.54 | 0 | 0.797 | - |
| millworks | supplier | physical | True | 0.628 | 16 | 1.0 | 0 | 3 | 0 | 1453.5 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 24 | 1.0 | 0 | 1 | 0 | 280.19 | 0 | 0.495 | - |
| evergrade | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` trail running shoes: principal's interest in 'outdoor' is 0.63; utility 0.59; x_rank position 0
- `accept` economics primer: exploring 'books', which the principal never rated (picked by x_rank)
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` league preview: principal's interest in 'sports' is 0.63; utility 0.52
- `accept` training science: free and matches need 'need a good read on transfer rumours (sports)' (fit 0.73)
- `accept` rates outlook: principal's interest in 'markets' is 0.68; utility 0.64
- `accept` cast iron pan: principal's interest in 'home' is 0.73; utility 0.63
- `accept` match analysis: principal's interest in 'sports' is 0.73; utility 0.63
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.42; utility 0.37
- `accept` FX weekly: principal's interest in 'markets' is 0.62; utility 0.59; recommended by a friend
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.60; utility 0.56; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 64%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 8.51 vs limit 23.38; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 9 not reached yet, 1 open intents, acceptance so far 58%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 33.23 vs limit 68.7
