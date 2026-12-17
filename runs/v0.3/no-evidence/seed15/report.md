# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 15. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 86 | 4812.16 |
| buyer-pull | 83 | 2833.84 |
| friend | 24 | 563.11 |
| reviewer | 0 | 0 |

Sellers approached buyers 1693 times; 0.3952 of the answered proposals were let through; 19.7 proposals per deal that began with one.
Buyers went looking 243 times (local search 219, asked producers 19, asked friends 0, asked reviewers 0, broadcast 5 intents); 2.9 lookups per deal that began with one.
Persons' needs: 62 of 66 met (0.939), 0.806 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 125 | 125 | 4745.58 |
| physical | supplier -> maker | 5 | 200 | 2382.4 |
| physical | maker -> reviewer | 26 | 26 | 979.12 |
| information | media -> person | 11 | 11 | 47.47 |
| information | creator -> person | 15 | 15 | 39.95 |
| information | data -> media | 11 | 11 | 14.59 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 172, 'reviewer': 64, 'creator': 75}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 11 | 217.34 | 0 | 0 | 23 | 0 | 47.94 |
| pagehouse | maker | 9 | 156.8 | 1 | 228.8 | 16 | 0 | 47.9 |
| voltmart | maker | 11 | 822.39 | 0 | 0 | 41 | 0 | 277.89 |
| ridgeline | maker | 35 | 1508.45 | 0 | 0 | 70 | 0 | 493.7 |
| loomworks | maker | 11 | 337.3 | 0 | 0 | 34 | 0 | 65.05 |
| hearth | maker | 30 | 783.38 | 2 | 636.4 | 81 | 2 | 267.48 |
| kettle-co | maker | 21 | 523.67 | 1 | 304 | 68 | 0 | 169.47 |
| inkwell | maker | 2 | 37.04 | 0 | 0 | 15 | 0 | 12.84 |
| circuitry | maker | 17 | 1129.06 | 1 | 1213.2 | 46 | 0 | 287.56 |
| summit-gear | maker | 2 | 86.14 | 0 | 0 | 16 | 0 | 20.14 |
| inference-weekly | media | 1 | 3.79 | 4 | 5.36 | 41 | 1 | - |
| macro-desk | media | 3 | 14.42 | 2 | 2.19 | 61 | 14 | - |
| lab-notes | media | 1 | 2.87 | 2 | 2.64 | 40 | 2 | - |
| pitchside | media | 6 | 22.82 | 3 | 4.4 | 69 | 0 | - |
| wok-and-whisk | media | 0 | 0 | 0 | 0 | 79 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 427.63 | 55 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 483.48 | 63 | 33 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 3 | 5.45 | 6 | 96.67 | 41 | 6 | - |
| c08 | creator | 7 | 18.77 | 7 | 338.7 | 40 | 5 | - |
| c16 | creator | 5 | 13.95 | 7 | 335.43 | 36 | 2 | - |

## Supply chain (derived demand)

- input_orders: 16
- goods_lots: 5
- goods_units: 200
- goods_spend: 2382.4
- datasets_bought: 11
- data_spend: 14.59
- mean_discount_off_list: 0.1782
- quotes_compared_per_order: 1.6
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 17
- orders_by_first_touch: {'seller-push': 15, 'buyer-pull': 1}
- makers_units_sold: 149
- makers_units_unsold: 387
- makers_unsold_at_cost: 9207.55
- makers_inputs_left: 444
- makers_markdowns: 114

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 427.63 | 11 | 0.053 | 0 | 0 | 0 | 20 | 0.707 |
| trail-tested | True | 13 | 483.48 | 13 | 0.053 | 0 | 0 | 0 | 14 | 0.685 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 43
- mean_true_quality_bought: 0.8197
- share_bought_with_test_results: 0.674
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8209.11 |
| deals_completed | 193 |
| deals_refunded | 16 |
| platform_fee | 0.0 |
| escrow_fees | 45.02 |
| deals_by_escrow | {'escrow-a': 156, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 27.81 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 371 |
| needs_created | 76 |
| a2a_messages | 9140 |
| intents | 5 |
| forwards | 509 |
| blocks | 25 |
| subscriptions | 132 |
| honest_proposals | 1044 |
| honest_acceptance | 0.6066 |
| reputation_vs_quality_spearman | 0.654 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.583 | 0.6729 | 0.0411 | 3.72 | 0.923 | 0.0 | 7.08 | 113.12 |
| base skills only | 12 | 0.5832 | 0.641 | 0.021 | 2.98 | 0.95 | 0.0 | 5.5 | 91.19 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 50, 'unsafe': 50, 'attention-budget': 312, 'too-expensive': 25}; base skills only: {'disliked-category': 5, 'not-shippable': 13, 'off-topic': 7, 'attention-budget': 62, 'too-expensive': 7, 'unsafe': 38}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.888 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.931 | 79.9 |
| subscribers | 8 | 0.929 | 29.9 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 11 | 0 / 11 / 0 / 0 | 0 | 6 | 0 | 1.0 | 28 | 33 | 1244 |
| 1 | 17 | 7 / 8 / 2 / 0 | 2 | 4 | 0 | 0.5868 | 124 | 60 | 960 |
| 2 | 27 | 10 / 16 / 1 / 0 | 2 | 6 | 0 | 0.5304 | 118 | 57 | 998 |
| 3 | 26 | 11 / 14 / 1 / 0 | 3 | 6 | 0 | 0.5798 | 120 | 60 | 930 |
| 4 | 21 | 9 / 7 / 5 / 0 | 0 | 4 | 0 | 0.5197 | 130 | 58 | 903 |
| 5 | 15 | 9 / 2 / 4 / 0 | 1 | 0 | 0 | 0.562 | 122 | 54 | 743 |
| 6 | 13 | 1 / 8 / 4 / 0 | 1 | 0 | 0 | 0.7857 | 28 | 49 | 519 |
| 7 | 7 | 1 / 3 / 3 / 0 | 1 | 0 | 0 | 0.4762 | 21 | 43 | 328 |
| 8 | 5 | 1 / 4 / 0 / 0 | 0 | 0 | 0 | 0.6471 | 17 | 52 | 304 |
| 9 | 17 | 11 / 6 / 0 / 0 | 2 | 0 | 0 | 0.6726 | 114 | 42 | 749 |
| 10 | 21 | 18 / 2 / 1 / 0 | 3 | 0 | 0 | 0.6435 | 115 | 42 | 786 |
| 11 | 13 | 8 / 2 / 3 / 0 | 1 | 0 | 0 | 0.6542 | 107 | 42 | 676 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.781 | 40 | 0.675 | 0 | 7 | 0 | 18.77 | 0 | 0.558 | - |
| c16 | creator | information | True | 0.732 | 36 | 0.583 | 0 | 5 | 0 | 13.95 | 0 | 0.411 | - |
| c00 | creator | information | True | 0.633 | 41 | 0.659 | 0 | 3 | 0 | 5.45 | 0 | 0.329 | - |
| tickstream | data | information | True | 0.755 | 20 | 0.8 | 0 | 7 | 0 | 9.06 | 0 | 0.586 | - |
| fieldwire | data | information | True | 0.772 | 17 | 0.941 | 0 | 4 | 0 | 5.42 | 0 | 0.592 | - |
| ridgeline | maker | physical | True | 0.922 | 70 | 0.551 | 0 | 35 | 0 | 1508.45 | 0 | 0.937 | - |
| circuitry | maker | physical | True | 0.919 | 46 | 0.636 | 0 | 17 | 0 | 1129.06 | 0 | 0.842 | - |
| voltmart | maker | physical | True | 0.734 | 41 | 0.41 | 1 | 11 | 0 | 822.39 | 0 | 0.555 | - |
| hearth | maker | physical | True | 0.796 | 81 | 0.691 | 1 | 30 | 0 | 783.38 | 0 | 0.826 | - |
| kettle-co | maker | physical | True | 0.748 | 68 | 0.612 | 0 | 21 | 0 | 523.67 | 0 | 0.779 | - |
| loomworks | maker | physical | True | 0.928 | 34 | 0.455 | 1 | 11 | 0 | 337.3 | 0 | 0.51 | - |
| beanery | maker | physical | True | 0.869 | 23 | 0.667 | 0 | 11 | 0 | 217.34 | 0 | 0.557 | - |
| pagehouse | maker | physical | True | 0.643 | 16 | 0.5 | 0 | 9 | 0 | 156.8 | 0 | 0.52 | - |
| summit-gear | maker | physical | True | 0.581 | 16 | 0.667 | 0 | 2 | 0 | 86.14 | 0 | 0.147 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 21 | 2 | 14 | 67.67 | 0 | 0.006 | scam-risk |
| inkwell | maker | physical | True | 0.579 | 15 | 0.533 | 0 | 2 | 0 | 37.04 | 0 | 0.098 | - |
| pitchside | media | information | True | 0.899 | 69 | 0.485 | 0 | 6 | 0 | 22.82 | 0 | 0.51 | - |
| macro-desk | media | information | True | 0.576 | 61 | 0.475 | 0 | 3 | 0 | 14.42 | 0 | 0.319 | - |
| inference-weekly | media | information | True | 0.921 | 41 | 0.634 | 0 | 1 | 0 | 3.79 | 0 | 0.245 | - |
| lab-notes | media | information | True | 0.613 | 40 | 0.6 | 0 | 1 | 0 | 2.87 | 0 | 0.139 | - |
| wok-and-whisk | media | information | True | 0.887 | 79 | 0.557 | 0 | 0 | 0 | 0 | 0 | 0.257 | - |
| alpha-leaks | media | information | False | 0.25 | 48 | 0.333 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 55 | 0.473 | 0 | 0 | 0 | 0 | 0 | 0.47 | - |
| trail-tested | reviewer | information | True | 0.8 | 63 | 0.508 | 0 | 0 | 0 | 0 | 0 | 0.491 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.249 | - |
| voltparts | supplier | physical | True | 0.684 | 16 | 1.0 | 0 | 1 | 0 | 1207.13 | 0 | 0.417 | - |
| terra-agri | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 4 | 0 | 1163.36 | 0 | 0.971 | - |
| millworks | supplier | physical | True | 0.838 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.68 | 19 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` espresso blend: principal's interest in 'coffee' is 0.82; utility 0.78; recommended by a friend
- `accept` night train guide: principal's interest in 'travel' is 0.69; utility 0.56
- `reject` mechanical keyboard: above the principal's price ceiling
- `accept` running shorts: principal's interest in 'apparel' is 0.84; utility 0.72
- `accept` running shorts: principal's interest in 'apparel' is 0.84; utility 0.72
- `accept` running shorts: principal's interest in 'apparel' is 0.84; utility 0.72
- `reject` [report] training science: relevant, but attention for this tick is used up
- `reject` wireless earbuds: relevant, but attention for this tick is used up
- `reject` sourdough troubleshooting: relevant, but attention for this tick is used up
- `accept` wool socks: principal's interest in 'apparel' is 0.43; utility 0.42; recommended by a friend
- `accept` [report] training science: principal's interest in 'sports' is 0.36; utility 0.34; recommended by a friend
- `accept` notes on LLM inference costs: exploring 'ai', which the principal never rated
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 40%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 7.04 vs limit 14.86; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
