# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 193 | 5556.63 |
| friend | 33 | 223.7 |
| reviewer | 54 | 2091.48 |

Sellers approached buyers 34 times; 0.1364 of the answered proposals were let through; 34.0 proposals per deal that began with one.
Buyers went looking 533 times (local search 432, asked producers 36, asked friends 0, asked reviewers 57, broadcast 8 intents); 2.8 lookups per deal that began with one.
Persons' needs: 90 of 96 met (0.938), 0.833 of those in the round they came up. 14 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> reviewer | 94 | 94 | 3318.54 |
| physical | maker -> person | 76 | 76 | 3136.13 |
| physical | supplier -> maker | 2 | 80 | 1152.8 |
| information | media -> person | 42 | 42 | 170.01 |
| information | data -> media | 45 | 45 | 51.99 |
| information | creator -> person | 21 | 21 | 42.34 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 2, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 88.56 | 0 | 0 | 0 | 0 | 26.96 |
| pagehouse | maker | 4 | 60.83 | 0 | 0 | 0 | 0 | 12.43 |
| voltmart | maker | 3 | 207.56 | 1 | 878 | 2 | 1 | 59.06 |
| ridgeline | maker | 13 | 541.61 | 0 | 0 | 4 | 0 | 170.36 |
| loomworks | maker | 10 | 328.44 | 0 | 0 | 4 | 0 | 80.94 |
| hearth | maker | 10 | 231.8 | 0 | 0 | 0 | 0 | 54.7 |
| kettle-co | maker | 10 | 269.4 | 1 | 274.8 | 0 | 1 | 96.15 |
| inkwell | maker | 4 | 65.9 | 0 | 0 | 0 | 0 | 17.5 |
| circuitry | maker | 6 | 449.46 | 0 | 0 | 4 | 0 | 152.46 |
| summit-gear | maker | 11 | 581.19 | 0 | 0 | 0 | 0 | 218.19 |
| roast-lab | maker | 11 | 226.4 | 0 | 0 | 0 | 0 | 57.0 |
| bindery | maker | 2 | 31.64 | 0 | 0 | 0 | 0 | 7.44 |
| ampere | maker | 10 | 632.94 | 0 | 0 | 4 | 0 | 137.94 |
| trailhead | maker | 12 | 529.55 | 0 | 0 | 0 | 0 | 133.55 |
| weft | maker | 11 | 352.21 | 0 | 0 | 4 | 0 | 79.96 |
| claywork | maker | 8 | 217.58 | 0 | 0 | 0 | 0 | 63.58 |
| drip-house | maker | 11 | 258.8 | 0 | 0 | 0 | 0 | 66.3 |
| folio | maker | 6 | 94.65 | 0 | 0 | 0 | 0 | 22.05 |
| wattage | maker | 22 | 1094.22 | 0 | 0 | 4 | 0 | 307.72 |
| inference-weekly | media | 0 | 0 | 6 | 6.9 | 0 | 6 | - |
| macro-desk | media | 6 | 14.13 | 5 | 5.97 | 0 | 5 | - |
| lab-notes | media | 3 | 13.41 | 4 | 4.52 | 0 | 4 | - |
| pitchside | media | 2 | 7.06 | 4 | 4.29 | 0 | 4 | - |
| wok-and-whisk | media | 11 | 35.85 | 3 | 3.61 | 0 | 3 | - |
| gradient-post | media | 4 | 13.67 | 4 | 4.65 | 0 | 4 | - |
| ledger-line | media | 2 | 9.75 | 5 | 5.97 | 0 | 5 | - |
| orbit-digest | media | 7 | 36.32 | 5 | 5.55 | 0 | 5 | - |
| fulltime-report | media | 2 | 6.54 | 4 | 4.55 | 0 | 4 | - |
| pantry-notes | media | 5 | 22.93 | 5 | 5.98 | 0 | 7 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 782.7 | 0 | 44 | - |
| trail-tested | reviewer | 0 | 0 | 24 | 853.71 | 0 | 45 | - |
| fair-test | reviewer | 0 | 0 | 22 | 771.18 | 0 | 43 | - |
| north-bench | reviewer | 0 | 0 | 24 | 842.94 | 0 | 46 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 0 | 0 | 2 | 4.99 | 0 | 4 | - |
| c08 | creator | 5 | 15.21 | 1 | 37.1 | 0 | 3 | - |
| c15 | creator | 14 | 20.09 | 2 | 40.05 | 0 | 2 | - |
| c23 | creator | 2 | 4.49 | 1 | 13.91 | 0 | 17 | - |
| c31 | creator | 0 | 0 | 2 | 9.66 | 0 | 8 | - |
| c38 | creator | 0 | 0 | 4 | 8.03 | 0 | 5 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 2
- goods_units: 80
- goods_spend: 1152.8
- datasets_bought: 45
- data_spend: 51.99
- mean_discount_off_list: 0.1619
- quotes_compared_per_order: 3.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 47
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 168
- makers_units_unsold: 609
- makers_unsold_at_cost: 15117.65
- makers_inputs_left: 743
- makers_markdowns: 233

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 782.7 | 22 | 0.036 | 44 | 25.52 | 22 | 41 | 0.632 |
| trail-tested | True | 24 | 853.71 | 24 | 0.035 | 42 | 50.3 | 23 | 30 | 0.53 |
| fair-test | True | 22 | 771.18 | 22 | 0.049 | 11 | 6.73 | 6 | 30 | 0.518 |
| north-bench | True | 24 | 842.94 | 24 | 0.051 | 17 | 2.85 | 4 | 30 | 0.507 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 57
- mean_true_quality_bought: 0.8463
- share_bought_with_test_results: 0.86
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 48
- evidence_requests: 57

## Totals

| metric | value |
|---|---|
| gmv | 7871.81 |
| deals_completed | 280 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 42.08 |
| deals_by_escrow | {'escrow-a': 241, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 101.29 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 718 |
| needs_created | 126 |
| a2a_messages | 9503 |
| intents | 8 |
| forwards | 578 |
| blocks | 0 |
| subscriptions | 155 |
| honest_proposals | 26 |
| honest_acceptance | 0.2143 |
| reputation_vs_quality_spearman | 0.256 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5744 | 0.6789 | 0.0041 | 1.77 | 0.958 | 0.0 | 2.91 | 38.45 |
| base skills only | 23 | 0.5339 | 0.701 | 0.0052 | 1.41 | 0.917 | 0.0 | 3.13 | 37.43 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 157, 'off-topic': 30, 'too-expensive': 10}; base skills only: {'not-shippable': 3, 'attention-budget': 13, 'unsafe': 1, 'off-topic': 3, 'too-expensive': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.89 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.975 | 0.0 |
| subscribers | 19 | 0.905 | 0.0 |
| private | 5 | 0.929 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 0 / 16 / 0 / 0 | 2 | 9 | 0 | 1.0 | 0 | 0 | 2109 |
| 1 | 18 | 0 / 18 / 0 / 0 | 3 | 11 | 0 | - | 0 | 0 | 647 |
| 2 | 36 | 0 / 27 / 2 / 7 | 6 | 11 | 0 | 0.0 | 2 | 1 | 902 |
| 3 | 30 | 0 / 21 / 6 / 3 | 5 | 12 | 0 | 0.1429 | 7 | 2 | 712 |
| 4 | 32 | 0 / 26 / 2 / 4 | 5 | 12 | 0 | - | 0 | 1 | 760 |
| 5 | 20 | 0 / 17 / 0 / 3 | 4 | 11 | 0 | 0.2 | 5 | 0 | 577 |
| 6 | 27 | 0 / 22 / 1 / 4 | 4 | 12 | 0 | 0.2857 | 7 | 3 | 695 |
| 7 | 25 | 0 / 17 / 4 / 4 | 3 | 12 | 0 | 0.0 | 2 | 0 | 666 |
| 8 | 28 | 0 / 13 / 10 / 5 | 5 | 4 | 0 | - | 0 | 0 | 716 |
| 9 | 17 | 0 / 5 / 5 / 7 | 2 | 0 | 0 | 0.3333 | 2 | 1 | 574 |
| 10 | 16 | 0 / 5 / 1 / 10 | 4 | 0 | 0 | 0.0 | 1 | 0 | 612 |
| 11 | 15 | 0 / 6 / 2 / 7 | 4 | 0 | 0 | - | 0 | 0 | 533 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c15 | creator | information | True | 0.882 | 0 | - | 0 | 14 | 0 | 20.09 | 0 | 0.64 | - |
| c08 | creator | information | True | 0.592 | 0 | - | 0 | 5 | 0 | 15.21 | 0 | 0.543 | - |
| c23 | creator | information | True | 0.878 | 0 | - | 0 | 2 | 0 | 4.49 | 0 | 0.305 | - |
| c00 | creator | information | True | 0.693 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.134 | - |
| c31 | creator | information | True | 0.835 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.276 | - |
| c38 | creator | information | True | 0.793 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.311 | - |
| signalbase | data | information | True | 0.895 | 0 | 1.0 | 0 | 17 | 0 | 19.54 | 0 | 0.991 | - |
| openfield | data | information | True | 0.66 | 0 | - | 0 | 14 | 0 | 15.38 | 0 | 0.88 | - |
| fieldwire | data | information | True | 0.901 | 0 | - | 0 | 12 | 0 | 14.25 | 0 | 0.932 | - |
| tickstream | data | information | True | 0.858 | 0 | - | 0 | 2 | 0 | 2.37 | 0 | 0.236 | - |
| wattage | maker | physical | True | 0.757 | 4 | 0.0 | 0 | 22 | 0 | 1094.22 | 0 | 0.999 | - |
| ampere | maker | physical | True | 0.844 | 4 | 0.0 | 0 | 10 | 0 | 632.94 | 0 | 0.407 | - |
| summit-gear | maker | physical | True | 0.823 | 0 | - | 0 | 11 | 0 | 581.19 | 0 | 0.747 | - |
| ridgeline | maker | physical | True | 0.645 | 4 | 0.5 | 0 | 13 | 0 | 541.61 | 0 | 0.61 | - |
| trailhead | maker | physical | True | 0.86 | 0 | - | 0 | 12 | 0 | 529.55 | 0 | 0.843 | - |
| circuitry | maker | physical | True | 0.794 | 4 | 0.5 | 0 | 6 | 0 | 449.46 | 0 | 0.592 | - |
| weft | maker | physical | True | 0.903 | 4 | 0.0 | 0 | 11 | 0 | 352.21 | 0 | 0.847 | - |
| loomworks | maker | physical | True | 0.856 | 4 | 0.0 | 0 | 10 | 0 | 328.44 | 0 | 0.656 | - |
| kettle-co | maker | physical | True | 0.749 | 0 | - | 0 | 10 | 0 | 269.4 | 0 | 0.767 | - |
| drip-house | maker | physical | True | 0.793 | 0 | - | 0 | 11 | 0 | 258.8 | 0 | 0.536 | - |
| hearth | maker | physical | True | 0.907 | 0 | - | 0 | 10 | 0 | 231.8 | 0 | 0.477 | - |
| roast-lab | maker | physical | True | 0.948 | 0 | - | 0 | 11 | 0 | 226.4 | 0 | 0.686 | - |
| claywork | maker | physical | True | 0.944 | 0 | - | 0 | 8 | 0 | 217.58 | 0 | 0.56 | - |
| voltmart | maker | physical | True | 0.572 | 2 | 0.0 | 0 | 3 | 0 | 207.56 | 0 | 0.744 | - |
| folio | maker | physical | True | 0.68 | 0 | - | 0 | 6 | 0 | 94.65 | 0 | 0.187 | - |
| beanery | maker | physical | True | 0.585 | 0 | - | 0 | 4 | 0 | 88.56 | 0 | 0.142 | - |
| brandz-outlet | maker | physical | False | 0.05 | 8 | 0.0 | 0 | 2 | 13 | 67.67 | 0 | 0.008 | scam-risk |
| inkwell | maker | physical | True | 0.856 | 0 | - | 0 | 4 | 0 | 65.9 | 0 | 0.169 | - |
| pagehouse | maker | physical | True | 0.687 | 0 | - | 0 | 4 | 0 | 60.83 | 0 | 0.191 | - |
| bindery | maker | physical | True | 0.93 | 0 | - | 0 | 2 | 0 | 31.64 | 0 | 0.155 | - |
| orbit-digest | media | information | True | 0.69 | 0 | - | 0 | 7 | 0 | 36.32 | 0 | 0.484 | - |
| wok-and-whisk | media | information | True | 0.828 | 0 | - | 0 | 11 | 0 | 35.85 | 0 | 0.789 | - |
| pantry-notes | media | information | True | 0.615 | 0 | - | 0 | 5 | 0 | 22.93 | 0 | 0.601 | - |
| macro-desk | media | information | True | 0.73 | 0 | - | 0 | 6 | 0 | 14.13 | 0 | 0.682 | - |
| gradient-post | media | information | True | 0.785 | 0 | - | 0 | 4 | 0 | 13.67 | 0 | 0.562 | - |
| lab-notes | media | information | True | 0.937 | 0 | - | 0 | 3 | 0 | 13.41 | 0 | 0.459 | - |
| ledger-line | media | information | True | 0.859 | 0 | - | 0 | 2 | 0 | 9.75 | 0 | 0.441 | - |
| pitchside | media | information | True | 0.742 | 0 | - | 0 | 2 | 0 | 7.06 | 0 | 0.38 | - |
| fulltime-report | media | information | True | 0.619 | 0 | - | 0 | 2 | 0 | 6.54 | 0 | 0.357 | - |
| inference-weekly | media | information | True | 0.793 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.231 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.083 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.684 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.698 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.693 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.696 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.351 | - |
| siliconyard | supplier | physical | True | 0.854 | 0 | - | 0 | 1 | 0 | 873.61 | 0 | 0.737 | - |
| highland-coop | supplier | physical | True | 0.777 | 0 | - | 0 | 1 | 0 | 273.43 | 0 | 0.758 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.628 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.614 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.655 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.871 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.636 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` training science: principal's interest in 'sports' is 0.48; utility 0.38; recommended by a friend
- `accept` match analysis: principal's interest in 'sports' is 0.48; utility 0.38; recommended by a friend
- `accept` match analysis: principal's interest in 'sports' is 0.48; utility 0.38; recommended by a friend
- `accept` training science: principal's interest in 'sports' is 0.80; utility 0.64; recommended by a friend
- `accept` match analysis: principal's interest in 'sports' is 0.80; utility 0.64; recommended by a friend
- `accept` [test] rain jacket: exploring 'apparel', which the principal never rated
- `accept` portable ssd: principal's interest in 'electronics' is 0.80; utility 0.70; recommended by a friend
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.61; utility 0.58
- `accept` spice blending: principal's interest in 'cooking' is 0.61; utility 0.54
- `accept` [test] history of computing: exploring 'books', which the principal never rated
- `reject` CRISPR explainer: relevant, but attention for this tick is used up
- `reject` [report] CRISPR explainer: relevant, but attention for this tick is used up
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 12 agents interested in electronics, 12 not reached yet, 1 open intents, acceptance so far 20%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 26.41 vs limit 59.26; also asking 2 other seller(s) for a price
