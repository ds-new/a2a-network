# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 12. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 99 | 4719.4 |
| buyer-pull | 38 | 1408.6 |
| friend | 21 | 726.63 |
| reviewer | 12 | 533.35 |

Sellers approached buyers 1656 times; 0.4178 of the answered proposals were let through; 16.7 proposals per deal that began with one.
Buyers went looking 385 times (local search 317, asked producers 25, asked friends 0, asked reviewers 36, broadcast 7 intents); 10.1 lookups per deal that began with one.
Persons' needs: 56 of 79 met (0.709), 0.714 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 92 | 92 | 3713.99 |
| physical | supplier -> maker | 4 | 160 | 2650.8 |
| physical | maker -> reviewer | 24 | 24 | 892.49 |
| information | media -> person | 19 | 19 | 77.56 |
| information | creator -> person | 10 | 10 | 28.89 |
| information | data -> media | 21 | 21 | 24.25 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 34, 'media': 154, 'reviewer': 70, 'creator': 83}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 104.36 | 0 | 0 | 32 | 0 | 27.36 |
| pagehouse | maker | 4 | 66.39 | 0 | 0 | 24 | 0 | 17.99 |
| voltmart | maker | 1 | 87.07 | 1 | 1028 | 2 | 0 | 37.57 |
| ridgeline | maker | 19 | 790.27 | 1 | 674.8 | 57 | 0 | 212.77 |
| loomworks | maker | 5 | 192.18 | 0 | 0 | 25 | 0 | 68.43 |
| hearth | maker | 19 | 498.27 | 1 | 358.8 | 68 | 1 | 147.92 |
| kettle-co | maker | 19 | 532.6 | 0 | 0 | 63 | 0 | 178.4 |
| inkwell | maker | 5 | 81.76 | 0 | 0 | 23 | 0 | 21.26 |
| circuitry | maker | 18 | 1206.84 | 0 | 0 | 35 | 0 | 315.84 |
| summit-gear | maker | 19 | 894.18 | 1 | 589.2 | 45 | 1 | 267.18 |
| inference-weekly | media | 3 | 8.52 | 6 | 6.84 | 49 | 3 | - |
| macro-desk | media | 0 | 0 | 4 | 5.03 | 27 | 11 | - |
| lab-notes | media | 8 | 34.52 | 6 | 7.09 | 76 | 4 | - |
| pitchside | media | 7 | 24.87 | 3 | 3.11 | 43 | 9 | - |
| wok-and-whisk | media | 1 | 5.77 | 2 | 2.18 | 38 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 456.41 | 67 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 368.07 | 60 | 39 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 8 | 2 | - |
| c00 | creator | 5 | 14.8 | 2 | 145.59 | 65 | 7 | - |
| c08 | creator | 3 | 7.72 | 7 | 236.82 | 53 | 5 | - |
| c16 | creator | 2 | 5.91 | 2 | 84.84 | 20 | 24 | - |

## Supply chain (derived demand)

- input_orders: 25
- goods_lots: 4
- goods_units: 160
- goods_spend: 2650.8
- datasets_bought: 21
- data_spend: 24.25
- mean_discount_off_list: 0.185
- quotes_compared_per_order: 1.75
- production_blocked: 3
- shortages_reported: 3
- input_needs_opened: 27
- orders_by_first_touch: {'seller-push': 24, 'buyer-pull': 1}
- makers_units_sold: 114
- makers_units_unsold: 406
- makers_unsold_at_cost: 10267.5
- makers_inputs_left: 420
- makers_markdowns: 113

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 456.41 | 11 | 0.033 | 36 | 19.22 | 12 | 19 | 0.615 |
| trail-tested | True | 11 | 368.07 | 11 | 0.041 | 33 | 8.4 | 5 | 13 | 0.542 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.7308
- share_bought_with_test_results: 0.704
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 15
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 7387.98 |
| deals_completed | 170 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 41.47 |
| deals_by_escrow | {'escrow-a': 123, 'escrow-b': 47} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 61.22 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 377 |
| needs_created | 92 |
| a2a_messages | 8565 |
| intents | 7 |
| forwards | 409 |
| blocks | 23 |
| subscriptions | 126 |
| honest_proposals | 997 |
| honest_acceptance | 0.6596 |
| reputation_vs_quality_spearman | 0.28 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.567 | 0.6457 | 0.0267 | 3.65 | 0.703 | 0.0 | 4.08 | 55.62 |
| base skills only | 12 | 0.5416 | 0.6916 | 0.0257 | 2.97 | 0.714 | 0.0 | 6.0 | 80.58 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 34, 'attention-budget': 197, 'disliked-category': 14, 'unsafe': 123, 'too-expensive': 40}; base skills only: {'off-topic': 11, 'not-shippable': 64, 'attention-budget': 37, 'unsafe': 29, 'too-expensive': 2, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.75 | 73.6 |
| subscribers | 8 | 0.774 | 33.6 |
| private | 3 | 0.25 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 1 / 9 / 0 / 0 | 0 | 6 | 0 | 0.96 | 25 | 42 | 1278 |
| 1 | 17 | 12 / 5 / 0 / 0 | 2 | 2 | 0 | 0.6387 | 119 | 60 | 838 |
| 2 | 20 | 11 / 7 / 2 / 0 | 4 | 6 | 0 | 0.646 | 113 | 60 | 809 |
| 3 | 21 | 9 / 8 / 2 / 2 | 3 | 6 | 0 | 0.6239 | 117 | 61 | 853 |
| 4 | 17 | 8 / 4 / 4 / 1 | 3 | 3 | 0 | 0.6417 | 120 | 62 | 798 |
| 5 | 22 | 16 / 1 / 5 / 0 | 3 | 1 | 0 | 0.6356 | 117 | 47 | 813 |
| 6 | 6 | 3 / 0 / 3 / 0 | 1 | 0 | 0 | 0.7826 | 23 | 50 | 356 |
| 7 | 8 | 3 / 1 / 0 / 4 | 2 | 0 | 0 | 0.8 | 20 | 42 | 379 |
| 8 | 5 | 3 / 0 / 0 / 2 | 3 | 0 | 0 | 0.7222 | 19 | 42 | 363 |
| 9 | 15 | 11 / 0 / 2 / 2 | 2 | 0 | 1 | 0.6604 | 108 | 42 | 657 |
| 10 | 12 | 11 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6635 | 107 | 42 | 688 |
| 11 | 17 | 11 / 2 / 3 / 1 | 2 | 0 | 2 | 0.6442 | 109 | 42 | 733 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.637 | 65 | 0.585 | 0 | 5 | 0 | 14.8 | 0 | 0.65 | - |
| c08 | creator | information | True | 0.778 | 53 | 0.642 | 0 | 3 | 0 | 7.72 | 0 | 0.562 | - |
| c16 | creator | information | True | 0.725 | 20 | 0.55 | 0 | 2 | 0 | 5.91 | 0 | 0.209 | - |
| tickstream | data | information | True | 0.609 | 22 | 0.81 | 0 | 12 | 0 | 13.48 | 0 | 0.692 | - |
| fieldwire | data | information | True | 0.677 | 20 | 0.895 | 0 | 9 | 0 | 10.56 | 0 | 0.818 | - |
| circuitry | maker | physical | True | 0.674 | 35 | 0.629 | 0 | 18 | 0 | 1206.84 | 0 | 0.981 | - |
| summit-gear | maker | physical | True | 0.755 | 45 | 0.738 | 0 | 19 | 0 | 894.18 | 0 | 0.998 | - |
| ridgeline | maker | physical | True | 0.719 | 57 | 0.833 | 0 | 19 | 0 | 790.27 | 0 | 0.81 | - |
| kettle-co | maker | physical | True | 0.794 | 63 | 0.683 | 0 | 19 | 0 | 532.6 | 0 | 0.776 | - |
| hearth | maker | physical | True | 0.876 | 68 | 0.738 | 0 | 19 | 0 | 498.27 | 0 | 0.912 | - |
| loomworks | maker | physical | True | 0.94 | 25 | 0.44 | 1 | 5 | 0 | 192.18 | 0 | 0.477 | - |
| beanery | maker | physical | True | 0.878 | 32 | 0.774 | 0 | 5 | 0 | 104.36 | 0 | 0.495 | - |
| voltmart | maker | physical | True | 0.586 | 2 | 0.5 | 0 | 1 | 0 | 87.07 | 0 | 0.693 | - |
| inkwell | maker | physical | True | 0.693 | 23 | 0.48 | 0 | 5 | 0 | 81.76 | 2 | 0.347 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.012 | 30 | 2 | 8 | 67.67 | 0 | 0.017 | scam-risk |
| pagehouse | maker | physical | True | 0.869 | 24 | 0.8 | 0 | 4 | 0 | 66.39 | 1 | 0.358 | - |
| lab-notes | media | information | True | 0.634 | 76 | 0.553 | 0 | 8 | 0 | 34.52 | 0 | 0.574 | - |
| pitchside | media | information | True | 0.829 | 43 | 0.651 | 0 | 7 | 0 | 24.87 | 0 | 0.459 | - |
| inference-weekly | media | information | True | 0.565 | 49 | 0.531 | 0 | 3 | 0 | 8.52 | 0 | 0.173 | - |
| wok-and-whisk | media | information | True | 0.736 | 38 | 0.605 | 0 | 1 | 0 | 5.77 | 0 | 0.347 | - |
| macro-desk | media | information | True | 0.791 | 27 | 0.407 | 0 | 0 | 0 | 0 | 0 | 0.306 | - |
| alpha-leaks | media | information | False | 0.25 | 59 | 0.407 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 67 | 0.507 | 0 | 0 | 0 | 0 | 0 | 0.681 | - |
| trail-tested | reviewer | information | True | 0.8 | 60 | 0.533 | 0 | 0 | 0 | 0 | 0 | 0.616 | - |
| deal-radar | reviewer | information | False | 0.1 | 8 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.308 | - |
| millworks | supplier | physical | True | 0.884 | 21 | 1.0 | 0 | 2 | 0 | 1257.68 | 0 | 0.97 | - |
| evergrade | supplier | physical | True | 0.917 | 21 | 0.952 | 0 | 1 | 0 | 1022.86 | 0 | 0.703 | - |
| terra-agri | supplier | physical | True | 0.65 | 25 | 1.0 | 0 | 1 | 0 | 357.01 | 0 | 0.892 | - |
| voltparts | supplier | physical | True | 0.795 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [report] weeknight noodle recipes: does not match what the principal likes
- `reject` sourdough troubleshooting: does not match what the principal likes
- `reject` weeknight noodle recipes: does not match what the principal likes
- `accept` pour-over kit: principal's interest in 'coffee' is 0.32; utility 0.31; recommended by a friend
- `accept` [test] single-origin beans: principal's interest in 'coffee' is 0.32; utility 0.27
- `accept` poetry collection: exploring 'books', which the principal never rated
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.52; utility 0.31
- `reject` [report] CRISPR explainer: above the principal's price ceiling
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` [report] night train guide: principal's interest in 'travel' is 0.65; utility 0.61; recommended by a friend
- `accept` rail pass hacks: principal's interest in 'travel' is 0.65; utility 0.56
- `accept` [report] commodities note: principal's interest in 'markets' is 0.48; utility 0.43
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.67, list 34.11 vs limit 71.16; also asking 1 other seller(s) for a price
