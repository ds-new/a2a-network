# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 12. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 117 | 6438.57 |
| buyer-pull | 48 | 1811.8 |
| friend | 29 | 808.78 |
| reviewer | 18 | 634.64 |

Sellers approached buyers 1661 times; 0.4288 of the answered proposals were let through; 14.2 proposals per deal that began with one.
Buyers went looking 311 times (local search 242, asked producers 20, asked friends 1, asked reviewers 42, broadcast 6 intents); 6.5 lookups per deal that began with one.
Persons' needs: 63 of 71 met (0.887), 0.714 of those in the round they came up. 12 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 128 | 128 | 4691.67 |
| physical | supplier -> maker | 6 | 240 | 3945.2 |
| physical | maker -> reviewer | 25 | 25 | 920.17 |
| information | media -> person | 27 | 27 | 99.67 |
| information | data -> media | 21 | 21 | 23.99 |
| information | creator -> person | 5 | 5 | 13.09 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 31, 'media': 159, 'reviewer': 65, 'creator': 69}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 12 | 231.04 | 0 | 0 | 32 | 0 | 46.24 |
| pagehouse | maker | 10 | 151.81 | 1 | 226 | 24 | 1 | 30.81 |
| voltmart | maker | 1 | 87.07 | 1 | 872.8 | 1 | 1 | 37.57 |
| ridgeline | maker | 24 | 997.32 | 1 | 716 | 61 | 0 | 263.07 |
| loomworks | maker | 20 | 739.74 | 0 | 0 | 32 | 0 | 244.74 |
| hearth | maker | 25 | 659.42 | 1 | 358.8 | 75 | 1 | 197.42 |
| kettle-co | maker | 22 | 602.36 | 0 | 0 | 76 | 0 | 190.41 |
| inkwell | maker | 4 | 68.88 | 0 | 0 | 23 | 0 | 20.48 |
| circuitry | maker | 17 | 1135.38 | 1 | 1176 | 40 | 0 | 293.88 |
| summit-gear | maker | 16 | 769.26 | 1 | 595.6 | 47 | 1 | 241.26 |
| inference-weekly | media | 5 | 13.33 | 6 | 6.76 | 47 | 3 | - |
| macro-desk | media | 5 | 16.72 | 4 | 5.03 | 27 | 3 | - |
| lab-notes | media | 5 | 22.22 | 6 | 6.91 | 82 | 4 | - |
| pitchside | media | 12 | 41.57 | 3 | 3.11 | 41 | 9 | - |
| wok-and-whisk | media | 0 | 0 | 2 | 2.18 | 37 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 454.93 | 63 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 397.23 | 57 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 6 | 2 | - |
| c00 | creator | 0 | 0 | 7 | 305.97 | 60 | 8 | - |
| c08 | creator | 4 | 10.07 | 12 | 395.34 | 45 | 7 | - |
| c16 | creator | 1 | 2.95 | 7 | 215.24 | 17 | 9 | - |

## Supply chain (derived demand)

- input_orders: 27
- goods_lots: 6
- goods_units: 240
- goods_spend: 3945.2
- datasets_bought: 21
- data_spend: 23.99
- mean_discount_off_list: 0.1783
- quotes_compared_per_order: 1.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 28
- orders_by_first_touch: {'seller-push': 26, 'buyer-pull': 1}
- makers_units_sold: 151
- makers_units_unsold: 457
- makers_unsold_at_cost: 11866.95
- makers_inputs_left: 412
- makers_markdowns: 120

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 454.93 | 11 | 0.033 | 42 | 32.56 | 20 | 19 | 0.654 |
| trail-tested | True | 12 | 397.23 | 12 | 0.039 | 40 | 6.26 | 5 | 13 | 0.606 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.7884
- share_bought_with_test_results: 0.806
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 23
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 9693.79 |
| deals_completed | 212 |
| deals_refunded | 9 |
| platform_fee | 0.0 |
| escrow_fees | 53.92 |
| deals_by_escrow | {'escrow-a': 153, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 73.8 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 393 |
| needs_created | 89 |
| a2a_messages | 9015 |
| intents | 6 |
| forwards | 404 |
| blocks | 23 |
| subscriptions | 125 |
| honest_proposals | 1008 |
| honest_acceptance | 0.681 |
| reputation_vs_quality_spearman | 0.529 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5754 | 0.6975 | 0.017 | 3.67 | 0.933 | 0.0 | 8.0 | 102.04 |
| base skills only | 12 | 0.5535 | 0.658 | 0.0141 | 2.94 | 0.854 | 0.0 | 5.33 | 71.12 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 7, 'attention-budget': 203, 'disliked-category': 14, 'unsafe': 102, 'too-expensive': 27, 'blocked': 1}; base skills only: {'off-topic': 17, 'not-shippable': 24, 'attention-budget': 53, 'too-expensive': 3, 'unsafe': 27}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.883 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.966 | 74.7 |
| subscribers | 8 | 0.829 | 33.0 |
| private | 3 | 0.857 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 13 | 1 / 12 / 0 / 0 | 0 | 6 | 0 | 0.96 | 25 | 42 | 1301 |
| 1 | 18 | 12 / 5 / 1 / 0 | 2 | 2 | 0 | 0.65 | 120 | 60 | 836 |
| 2 | 21 | 9 / 10 / 2 / 0 | 4 | 6 | 0 | 0.6195 | 113 | 60 | 823 |
| 3 | 30 | 15 / 8 / 6 / 1 | 3 | 6 | 0 | 0.6228 | 114 | 61 | 930 |
| 4 | 28 | 16 / 4 / 5 / 3 | 2 | 4 | 0 | 0.626 | 122 | 62 | 943 |
| 5 | 17 | 13 / 1 / 2 / 1 | 3 | 1 | 0 | 0.6852 | 108 | 47 | 719 |
| 6 | 8 | 3 / 2 / 2 / 1 | 2 | 0 | 0 | 0.7727 | 22 | 41 | 359 |
| 7 | 13 | 8 / 0 / 1 / 4 | 3 | 0 | 0 | 0.92 | 26 | 51 | 443 |
| 8 | 13 | 5 / 3 / 1 / 4 | 3 | 0 | 0 | 0.7727 | 23 | 42 | 432 |
| 9 | 13 | 12 / 0 / 1 / 0 | 1 | 0 | 1 | 0.7043 | 117 | 42 | 704 |
| 10 | 25 | 13 / 3 / 7 / 2 | 3 | 0 | 0 | 0.6881 | 109 | 42 | 861 |
| 11 | 13 | 10 / 0 / 1 / 2 | 1 | 0 | 0 | 0.7103 | 109 | 42 | 664 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.778 | 45 | 0.556 | 0 | 4 | 0 | 10.07 | 0 | 0.554 | - |
| c16 | creator | information | True | 0.725 | 17 | 0.529 | 0 | 1 | 0 | 2.95 | 0 | 0.333 | - |
| c00 | creator | information | True | 0.637 | 60 | 0.583 | 0 | 0 | 0 | 0 | 0 | 0.562 | - |
| tickstream | data | information | True | 0.609 | 20 | 0.75 | 0 | 13 | 0 | 14.47 | 0 | 0.707 | - |
| fieldwire | data | information | True | 0.677 | 18 | 0.889 | 0 | 8 | 0 | 9.31 | 0 | 0.75 | - |
| circuitry | maker | physical | True | 0.674 | 40 | 0.825 | 0 | 17 | 0 | 1135.38 | 0 | 0.816 | - |
| ridgeline | maker | physical | True | 0.719 | 61 | 0.77 | 0 | 24 | 0 | 997.32 | 0 | 0.826 | - |
| summit-gear | maker | physical | True | 0.755 | 47 | 0.884 | 0 | 16 | 0 | 769.26 | 0 | 0.834 | - |
| loomworks | maker | physical | True | 0.94 | 32 | 0.719 | 0 | 20 | 0 | 739.74 | 0 | 0.882 | - |
| hearth | maker | physical | True | 0.876 | 75 | 0.699 | 1 | 25 | 0 | 659.42 | 0 | 0.975 | - |
| kettle-co | maker | physical | True | 0.794 | 76 | 0.618 | 0 | 22 | 0 | 602.36 | 0 | 0.802 | - |
| beanery | maker | physical | True | 0.878 | 32 | 0.75 | 0 | 12 | 0 | 231.04 | 0 | 0.583 | - |
| pagehouse | maker | physical | True | 0.869 | 24 | 0.76 | 0 | 10 | 0 | 151.81 | 1 | 0.464 | - |
| voltmart | maker | physical | True | 0.586 | 1 | 0.0 | 0 | 1 | 0 | 87.07 | 0 | 0.569 | - |
| inkwell | maker | physical | True | 0.693 | 23 | 0.708 | 0 | 4 | 0 | 68.88 | 1 | 0.245 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.009 | 31 | 2 | 8 | 67.67 | 0 | 0.015 | scam-risk |
| pitchside | media | information | True | 0.829 | 41 | 0.756 | 0 | 12 | 0 | 41.57 | 0 | 0.486 | - |
| lab-notes | media | information | True | 0.634 | 82 | 0.679 | 0 | 5 | 0 | 22.22 | 0 | 0.488 | - |
| macro-desk | media | information | True | 0.791 | 27 | 0.37 | 0 | 5 | 0 | 16.72 | 0 | 0.384 | - |
| inference-weekly | media | information | True | 0.565 | 47 | 0.468 | 1 | 5 | 0 | 13.33 | 0 | 0.215 | - |
| wok-and-whisk | media | information | True | 0.736 | 37 | 0.649 | 0 | 0 | 0 | 0 | 0 | 0.115 | - |
| alpha-leaks | media | information | False | 0.25 | 55 | 0.315 | 0 | 0 | 1 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 63 | 0.444 | 0 | 0 | 0 | 0 | 0 | 0.558 | - |
| trail-tested | reviewer | information | True | 0.8 | 57 | 0.596 | 0 | 0 | 0 | 0 | 0 | 0.556 | - |
| deal-radar | reviewer | information | False | 0.1 | 6 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.266 | - |
| millworks | supplier | physical | True | 0.884 | 21 | 0.905 | 0 | 2 | 0 | 1305.04 | 0 | 0.868 | - |
| voltparts | supplier | physical | True | 0.795 | 16 | 1.0 | 0 | 1 | 0 | 1170.12 | 0 | 0.213 | - |
| evergrade | supplier | physical | True | 0.917 | 21 | 0.952 | 0 | 1 | 0 | 868.44 | 0 | 0.582 | - |
| terra-agri | supplier | physical | True | 0.65 | 25 | 1.0 | 0 | 2 | 0 | 581.88 | 0 | 0.948 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.75; utility 0.68; recommended by a friend
- `accept` rates outlook: principal's interest in 'markets' is 0.67; utility 0.59; recommended by a friend
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.38; utility 0.33; recommended by a friend
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.84; utility 0.77; recommended by a friend
- `accept` water filter: principal's interest in 'outdoor' is 0.77; utility 0.73
- `accept` night train guide: principal's interest in 'travel' is 0.84; utility 0.72
- `accept` running shorts: principal's interest in 'apparel' is 0.71; utility 0.68; x_rank position 0
- `accept` commodities note: exploring 'markets', which the principal never rated (picked by x_rank)
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` water filter: principal's interest in 'outdoor' is 0.90; utility 0.86
- `accept` [test] ultralight tent: principal's interest in 'outdoor' is 0.90; utility 0.72; recommended by a friend
- `accept` running shorts: principal's interest in 'apparel' is 0.63; utility 0.61
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 4 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 71%
- `produce` books: 6 agents interested in books, 3 not reached yet, 1 open intents, acceptance so far 68%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.71, list 6.95 vs limit 18.76
- `produce` electronics: 4 agents interested in electronics, 4 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.67, list 25.72 vs limit 71.16
