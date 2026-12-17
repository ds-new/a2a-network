# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 174 | 5459.65 |
| friend | 26 | 319.32 |
| reviewer | 40 | 1641.27 |

Sellers approached buyers 28 times; 0.0541 of the answered proposals were let through; 28.0 proposals per deal that began with one.
Buyers went looking 537 times (local search 440, asked producers 36, asked friends 0, asked reviewers 53, broadcast 8 intents); 3.1 lookups per deal that began with one.
Persons' needs: 88 of 103 met (0.854), 0.898 of those in the round they came up. 16 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> reviewer | 78 | 78 | 2913.09 |
| physical | maker -> person | 67 | 67 | 2538.12 |
| physical | supplier -> maker | 3 | 120 | 1738.0 |
| information | media -> person | 31 | 31 | 138.23 |
| information | data -> media | 46 | 46 | 53.72 |
| information | creator -> person | 15 | 15 | 39.08 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 10 | 215.24 | 0 | 0 | 0 | 0 | 61.24 |
| pagehouse | maker | 4 | 68.92 | 0 | 0 | 0 | 0 | 20.52 |
| voltmart | maker | 11 | 843.33 | 0 | 0 | 4 | 0 | 298.83 |
| ridgeline | maker | 12 | 436.92 | 0 | 0 | 2 | 0 | 123.42 |
| loomworks | maker | 4 | 135.71 | 1 | 431.6 | 2 | 1 | 36.71 |
| hearth | maker | 4 | 101.4 | 0 | 0 | 0 | 0 | 32.1 |
| kettle-co | maker | 5 | 124.64 | 0 | 0 | 0 | 0 | 39.94 |
| inkwell | maker | 4 | 66.89 | 0 | 0 | 0 | 0 | 18.49 |
| circuitry | maker | 2 | 161.68 | 1 | 874.8 | 2 | 1 | 62.68 |
| summit-gear | maker | 10 | 441.81 | 0 | 0 | 0 | 0 | 111.81 |
| roast-lab | maker | 12 | 284.88 | 0 | 0 | 0 | 0 | 100.08 |
| bindery | maker | 4 | 71.03 | 0 | 0 | 0 | 0 | 22.63 |
| ampere | maker | 9 | 599.51 | 0 | 0 | 4 | 0 | 154.01 |
| trailhead | maker | 4 | 179.55 | 0 | 0 | 0 | 0 | 47.55 |
| weft | maker | 7 | 230.34 | 1 | 431.6 | 2 | 1 | 59.8 |
| claywork | maker | 14 | 342.45 | 0 | 0 | 0 | 0 | 72.95 |
| drip-house | maker | 10 | 240.79 | 0 | 0 | 0 | 0 | 71.39 |
| folio | maker | 5 | 80.59 | 0 | 0 | 0 | 0 | 20.09 |
| wattage | maker | 12 | 664.78 | 0 | 0 | 4 | 0 | 252.28 |
| inference-weekly | media | 8 | 31.89 | 6 | 6.42 | 0 | 6 | - |
| macro-desk | media | 5 | 28.86 | 4 | 4.28 | 0 | 4 | - |
| lab-notes | media | 2 | 8.86 | 5 | 5.78 | 0 | 5 | - |
| pitchside | media | 1 | 5.11 | 4 | 5.06 | 0 | 4 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.52 | 0 | 3 | - |
| gradient-post | media | 6 | 21.19 | 4 | 4.65 | 0 | 4 | - |
| ledger-line | media | 3 | 8.01 | 5 | 5.34 | 0 | 5 | - |
| orbit-digest | media | 4 | 19.12 | 6 | 7.46 | 0 | 6 | - |
| fulltime-report | media | 1 | 3.52 | 4 | 5.0 | 0 | 4 | - |
| pantry-notes | media | 1 | 5.84 | 5 | 6.21 | 0 | 5 | - |
| bench-lab | reviewer | 0 | 0 | 18 | 706.17 | 0 | 41 | - |
| trail-tested | reviewer | 0 | 0 | 20 | 723.29 | 0 | 42 | - |
| fair-test | reviewer | 0 | 0 | 18 | 706.65 | 0 | 42 | - |
| north-bench | reviewer | 0 | 0 | 20 | 708.97 | 0 | 41 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 0 | 0 | 3 | 35.2 | 0 | 14 | - |
| c08 | creator | 5 | 11.55 | 2 | 50.93 | 0 | 6 | - |
| c15 | creator | 2 | 4.37 | 2 | 86.33 | 0 | 8 | - |
| c23 | creator | 2 | 5.48 | 2 | 50.83 | 0 | 2 | - |
| c31 | creator | 0 | 0 | 2 | 103.47 | 0 | 6 | - |
| c38 | creator | 6 | 15.65 | 2 | 5.06 | 0 | 4 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 3
- goods_units: 120
- goods_spend: 1738.0
- datasets_bought: 46
- data_spend: 53.72
- mean_discount_off_list: 0.153
- quotes_compared_per_order: 3.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 143
- makers_units_unsold: 861
- makers_unsold_at_cost: 21741.08
- makers_inputs_left: 556
- makers_markdowns: 281

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 18 | 706.17 | 18 | 0.037 | 38 | 22.39 | 15 | 39 | 0.614 |
| trail-tested | True | 20 | 723.29 | 20 | 0.043 | 10 | 6.43 | 3 | 31 | 0.494 |
| fair-test | True | 18 | 706.65 | 18 | 0.055 | 23 | 10.21 | 9 | 31 | 0.537 |
| north-bench | True | 20 | 708.97 | 20 | 0.039 | 34 | 16.21 | 15 | 31 | 0.535 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 51
- mean_true_quality_bought: 0.8594
- share_bought_with_test_results: 0.863
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 39
- evidence_requests: 53

## Totals

| metric | value |
|---|---|
| gmv | 7420.24 |
| deals_completed | 240 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 39.89 |
| deals_by_escrow | {'escrow-a': 205, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 70.2 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 757 |
| needs_created | 127 |
| a2a_messages | 8760 |
| intents | 8 |
| forwards | 496 |
| blocks | 0 |
| subscriptions | 143 |
| honest_proposals | 20 |
| honest_acceptance | 0.1 |
| reputation_vs_quality_spearman | 0.482 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5244 | 0.6674 | 0.0066 | 1.66 | 0.842 | 0.0 | 2.35 | 24.81 |
| base skills only | 23 | 0.5266 | 0.6447 | 0.0047 | 1.54 | 0.87 | 0.0 | 2.57 | 38.44 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 172, 'off-topic': 90, 'unsafe': 11, 'too-expensive': 18}; base skills only: {'not-shippable': 41, 'attention-budget': 11, 'off-topic': 1, 'unsafe': 4, 'too-expensive': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.894 after learning vs 0.893 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.945 | 0.0 |
| subscribers | 19 | 0.725 | 0.0 |
| private | 5 | 0.875 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 0 / 16 / 0 / 0 | 3 | 12 | 0 | - | 0 | 0 | 2048 |
| 1 | 19 | 0 / 15 / 2 / 2 | 2 | 6 | 0 | - | 0 | 0 | 691 |
| 2 | 33 | 0 / 25 / 5 / 3 | 6 | 12 | 0 | - | 0 | 0 | 801 |
| 3 | 20 | 0 / 17 / 0 / 3 | 2 | 12 | 0 | - | 0 | 0 | 595 |
| 4 | 23 | 0 / 17 / 2 / 4 | 4 | 12 | 0 | 0.25 | 4 | 4 | 615 |
| 5 | 21 | 0 / 19 / 0 / 2 | 4 | 12 | 0 | 0.1 | 10 | 2 | 605 |
| 6 | 29 | 0 / 22 / 1 / 6 | 7 | 10 | 0 | 0.0 | 3 | 1 | 724 |
| 7 | 19 | 0 / 12 / 2 / 5 | 2 | 2 | 0 | 0.0 | 3 | 1 | 574 |
| 8 | 18 | 0 / 7 / 7 / 4 | 5 | 0 | 0 | - | 0 | 0 | 527 |
| 9 | 11 | 0 / 8 / 2 / 1 | 4 | 0 | 0 | - | 0 | 0 | 463 |
| 10 | 18 | 0 / 7 / 4 / 7 | 5 | 0 | 0 | - | 0 | 0 | 575 |
| 11 | 13 | 0 / 9 / 1 / 3 | 5 | 0 | 0 | - | 0 | 0 | 542 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c38 | creator | information | True | 0.701 | 0 | - | 0 | 6 | 0 | 15.65 | 0 | 0.538 | - |
| c08 | creator | information | True | 0.685 | 0 | - | 0 | 5 | 0 | 11.55 | 0 | 0.499 | - |
| c23 | creator | information | True | 0.628 | 0 | - | 0 | 2 | 0 | 5.48 | 0 | 0.6 | - |
| c15 | creator | information | True | 0.6 | 0 | - | 0 | 2 | 0 | 4.37 | 0 | 0.388 | - |
| c00 | creator | information | True | 0.518 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.319 | - |
| c31 | creator | information | True | 0.786 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.498 | - |
| tickstream | data | information | True | 0.655 | 0 | - | 0 | 21 | 0 | 25.24 | 0 | 0.973 | - |
| signalbase | data | information | True | 0.689 | 0 | - | 0 | 16 | 0 | 17.1 | 0 | 0.994 | - |
| fieldwire | data | information | True | 0.627 | 0 | - | 0 | 9 | 0 | 10.92 | 0 | 0.555 | - |
| openfield | data | information | True | 0.917 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.949 | 4 | 0.0 | 0 | 11 | 0 | 843.33 | 0 | 0.898 | - |
| wattage | maker | physical | True | 0.78 | 4 | 0.0 | 0 | 12 | 0 | 664.78 | 0 | 0.886 | - |
| ampere | maker | physical | True | 0.896 | 4 | 0.25 | 0 | 9 | 0 | 599.51 | 0 | 0.65 | - |
| summit-gear | maker | physical | True | 0.869 | 0 | - | 0 | 10 | 0 | 441.81 | 0 | 0.825 | - |
| ridgeline | maker | physical | True | 0.853 | 2 | 0.0 | 0 | 12 | 0 | 436.92 | 0 | 0.744 | - |
| claywork | maker | physical | True | 0.859 | 0 | - | 0 | 14 | 0 | 342.45 | 0 | 0.815 | - |
| roast-lab | maker | physical | True | 0.754 | 0 | - | 0 | 12 | 0 | 284.88 | 0 | 0.783 | - |
| drip-house | maker | physical | True | 0.58 | 0 | - | 0 | 10 | 0 | 240.79 | 0 | 0.409 | - |
| weft | maker | physical | True | 0.567 | 2 | 0.0 | 0 | 7 | 0 | 230.34 | 0 | 0.786 | - |
| beanery | maker | physical | True | 0.887 | 0 | - | 0 | 10 | 0 | 215.24 | 0 | 0.746 | - |
| trailhead | maker | physical | True | 0.904 | 0 | - | 0 | 4 | 0 | 179.55 | 0 | 0.288 | - |
| circuitry | maker | physical | True | 0.604 | 2 | 0.0 | 0 | 2 | 0 | 161.68 | 0 | 0.731 | - |
| loomworks | maker | physical | True | 0.593 | 2 | 0.5 | 0 | 4 | 0 | 135.71 | 0 | 0.691 | - |
| kettle-co | maker | physical | True | 0.718 | 0 | - | 0 | 5 | 0 | 124.64 | 0 | 0.36 | - |
| hearth | maker | physical | True | 0.635 | 0 | - | 0 | 4 | 0 | 101.4 | 0 | 0.185 | - |
| folio | maker | physical | True | 0.799 | 0 | - | 0 | 5 | 0 | 80.59 | 0 | 0.391 | - |
| bindery | maker | physical | True | 0.704 | 0 | - | 0 | 4 | 0 | 71.03 | 0 | 0.185 | - |
| pagehouse | maker | physical | True | 0.552 | 0 | - | 0 | 4 | 0 | 68.92 | 0 | 0.189 | - |
| brandz-outlet | maker | physical | False | 0.05 | 8 | 0.0 | 0 | 2 | 13 | 67.67 | 0 | 0.008 | scam-risk |
| inkwell | maker | physical | True | 0.585 | 0 | - | 0 | 4 | 0 | 66.89 | 0 | 0.199 | - |
| inference-weekly | media | information | True | 0.922 | 0 | - | 0 | 8 | 0 | 31.89 | 0 | 0.677 | - |
| macro-desk | media | information | True | 0.641 | 0 | - | 0 | 5 | 0 | 28.86 | 0 | 0.434 | - |
| gradient-post | media | information | True | 0.587 | 0 | - | 0 | 6 | 0 | 21.19 | 0 | 0.525 | - |
| orbit-digest | media | information | True | 0.786 | 0 | - | 0 | 4 | 0 | 19.12 | 0 | 0.448 | - |
| lab-notes | media | information | True | 0.662 | 0 | - | 0 | 2 | 0 | 8.86 | 0 | 0.424 | - |
| ledger-line | media | information | True | 0.942 | 0 | - | 0 | 3 | 0 | 8.01 | 0 | 0.475 | - |
| pantry-notes | media | information | True | 0.789 | 0 | - | 0 | 1 | 0 | 5.84 | 0 | 0.535 | - |
| pitchside | media | information | True | 0.85 | 0 | - | 0 | 1 | 0 | 5.11 | 0 | 0.452 | - |
| fulltime-report | media | information | True | 0.83 | 0 | - | 0 | 1 | 0 | 3.52 | 0 | 0.284 | - |
| wok-and-whisk | media | information | True | 0.574 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.261 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.137 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.668 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.671 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.668 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.668 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.351 | - |
| siliconyard | supplier | physical | True | 0.762 | 0 | - | 0 | 1 | 0 | 870.43 | 0 | 0.726 | - |
| evergrade | supplier | physical | True | 0.615 | 0 | - | 0 | 2 | 0 | 858.88 | 0 | 0.965 | - |
| terra-agri | supplier | physical | True | 0.763 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.633 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.829 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.605 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.667 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` commodities note: principal's interest in 'markets' is 0.62; utility 0.53
- `accept` earnings preview: principal's interest in 'markets' is 0.61; utility 0.55
- `accept` FX weekly: principal's interest in 'markets' is 0.61; utility 0.49
- `accept` [report] sourdough troubleshooting: principal's interest in 'cooking' is 0.86; utility 0.81; recommended by a friend
- `accept` cold brew concentrate: exploring 'coffee', which the principal never rated
- `accept` commodities note: principal's interest in 'markets' is 0.71; utility 0.68; recommended by a friend
- `buy` espresso blend: best match for need 'need espresso blend (coffee)': fit 1.00, trust 0.78, list 23.99 vs limit 30.85, tested quality 0.73 from 4 report(s); also asking 1 other seller(s) for a price
- `accept` espresso blend: principal's interest in 'coffee' is 0.80; utility 0.72
- `accept` pour-over kit: principal's interest in 'coffee' is 0.80; utility 0.71
- `accept` league preview: principal's interest in 'sports' is 0.72; utility 0.59; recommended by a friend
- `accept` commodities note: exploring 'markets', which the principal never rated
- `reject` sci-fi novel: does not ship to the principal
- `produce` coffee: 7 agents interested in coffee, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
