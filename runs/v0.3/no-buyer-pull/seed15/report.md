# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 15. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 101 | 4112.31 |
| buyer-pull | 0 | 0 |
| friend | 21 | 521.85 |
| reviewer | 0 | 0 |

Sellers approached buyers 1533 times; 0.4454 of the answered proposals were let through; 15.2 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 37 of 59 met (0.627), 0.297 of those in the round they came up. 6 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 92 | 92 | 3302.15 |
| physical | supplier -> maker | 1 | 40 | 1249.6 |
| information | media -> person | 8 | 8 | 35.04 |
| information | creator -> person | 11 | 11 | 33.2 |
| information | data -> media | 10 | 10 | 14.17 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 186, 'reviewer': 0, 'creator': 91}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 10 | 203.18 | 0 | 0 | 29 | 0 | 49.18 |
| pagehouse | maker | 4 | 65.01 | 0 | 0 | 15 | 0 | 16.61 |
| voltmart | maker | 7 | 499.09 | 0 | 0 | 40 | 0 | 152.59 |
| ridgeline | maker | 18 | 700.18 | 0 | 0 | 59 | 0 | 172.18 |
| loomworks | maker | 5 | 156.58 | 0 | 0 | 31 | 0 | 32.83 |
| hearth | maker | 19 | 472.3 | 0 | 0 | 81 | 0 | 129.65 |
| kettle-co | maker | 16 | 361.5 | 0 | 0 | 86 | 0 | 76.6 |
| inkwell | maker | 0 | 0 | 0 | 0 | 15 | 0 | 0 |
| circuitry | maker | 11 | 714.42 | 1 | 1249.6 | 46 | 0 | 169.92 |
| summit-gear | maker | 2 | 96.84 | 0 | 0 | 16 | 0 | 30.84 |
| inference-weekly | media | 1 | 3.91 | 4 | 5.79 | 39 | 0 | - |
| macro-desk | media | 1 | 4.3 | 0 | 0 | 53 | 0 | - |
| lab-notes | media | 0 | 0 | 1 | 1.32 | 38 | 0 | - |
| pitchside | media | 4 | 16.91 | 3 | 4.44 | 59 | 0 | - |
| wok-and-whisk | media | 2 | 8.34 | 2 | 2.62 | 55 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 0 | 0 | 6 | 146.86 | 42 | 0 | - |
| c08 | creator | 4 | 10.21 | 7 | 399.77 | 41 | 0 | - |
| c16 | creator | 7 | 20.65 | 4 | 233.29 | 39 | 0 | - |

## Supply chain (derived demand)

- input_orders: 11
- goods_lots: 1
- goods_units: 40
- goods_spend: 1249.6
- datasets_bought: 10
- data_spend: 14.17
- mean_discount_off_list: 0.1875
- quotes_compared_per_order: 1.0
- production_blocked: 8
- shortages_reported: 8
- input_needs_opened: 13
- orders_by_first_touch: {'seller-push': 11}
- makers_units_sold: 92
- makers_units_unsold: 377
- makers_unsold_at_cost: 9321.4
- makers_inputs_left: 351
- makers_markdowns: 130

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 20 | 0.517 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 14 | 0.392 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.8075
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 4634.16 |
| deals_completed | 122 |
| deals_refunded | 6 |
| platform_fee | 0.0 |
| escrow_fees | 25.85 |
| deals_by_escrow | {'escrow-a': 98, 'escrow-b': 24} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.47 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 353 |
| needs_created | 74 |
| a2a_messages | 7346 |
| intents | 0 |
| forwards | 425 |
| blocks | 23 |
| subscriptions | 95 |
| honest_proposals | 895 |
| honest_acceptance | 0.7146 |
| reputation_vs_quality_spearman | 0.669 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.6167 | 0.7158 | 0.0253 | 3.3 | 0.759 | 4.0 | 6.67 | 120.17 |
| base skills only | 12 | 0.6548 | 0.7194 | 0.0316 | 1.76 | 0.5 | 8.0 | 2.58 | 42.56 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 10, 'attention-budget': 171, 'too-expensive': 8, 'unsafe': 44}; base skills only: {'disliked-category': 5, 'off-topic': 7, 'attention-budget': 31, 'too-expensive': 2, 'unsafe': 39}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.903 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.767 | 72.2 |
| subscribers | 8 | 0.583 | 23.6 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 28 | 33 | 1075 |
| 1 | 9 | 8 / 0 / 1 / 0 | 0 | 0 | 0 | 0.7778 | 101 | 60 | 657 |
| 2 | 9 | 8 / 0 / 1 / 0 | 2 | 0 | 1 | 0.6436 | 102 | 57 | 640 |
| 3 | 12 | 11 / 0 / 1 / 0 | 2 | 0 | 1 | 0.7172 | 100 | 47 | 642 |
| 4 | 21 | 16 / 0 / 5 / 0 | 0 | 0 | 1 | 0.6602 | 103 | 32 | 765 |
| 5 | 10 | 8 / 0 / 2 / 0 | 1 | 0 | 0 | 0.6389 | 109 | 60 | 646 |
| 6 | 3 | 1 / 0 / 2 / 0 | 0 | 0 | 0 | 0.7778 | 18 | 60 | 295 |
| 7 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 1 | 1.0 | 11 | 60 | 214 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | 1.0 | 4 | 42 | 165 |
| 9 | 21 | 20 / 0 / 1 / 0 | 3 | 0 | 1 | 0.8056 | 112 | 53 | 771 |
| 10 | 21 | 15 / 0 / 6 / 0 | 0 | 0 | 1 | 0.6827 | 105 | 42 | 778 |
| 11 | 15 | 13 / 0 / 2 / 0 | 3 | 0 | 1 | 0.66 | 102 | 42 | 698 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.732 | 39 | 0.718 | 0 | 7 | 0 | 20.65 | 0 | 0.652 | - |
| c08 | creator | information | True | 0.781 | 41 | 0.707 | 0 | 4 | 0 | 10.21 | 0 | 0.706 | - |
| c00 | creator | information | True | 0.633 | 42 | 0.81 | 0 | 0 | 0 | 0 | 0 | 0.564 | - |
| tickstream | data | information | True | 0.755 | 19 | 1.0 | 0 | 5 | 0 | 7.06 | 0 | 0.61 | - |
| fieldwire | data | information | True | 0.772 | 16 | 1.0 | 0 | 5 | 0 | 7.01 | 0 | 0.838 | - |
| circuitry | maker | physical | True | 0.919 | 46 | 0.705 | 0 | 11 | 0 | 714.42 | 0 | 0.925 | - |
| ridgeline | maker | physical | True | 0.922 | 59 | 0.881 | 0 | 18 | 0 | 700.18 | 0 | 0.999 | - |
| voltmart | maker | physical | True | 0.734 | 40 | 0.703 | 0 | 7 | 0 | 499.09 | 0 | 0.672 | - |
| hearth | maker | physical | True | 0.796 | 81 | 0.705 | 0 | 19 | 0 | 472.3 | 0 | 0.805 | - |
| kettle-co | maker | physical | True | 0.748 | 86 | 0.635 | 1 | 16 | 0 | 361.5 | 0 | 0.631 | - |
| beanery | maker | physical | True | 0.869 | 29 | 0.607 | 1 | 10 | 0 | 203.18 | 0 | 0.695 | - |
| loomworks | maker | physical | True | 0.928 | 31 | 0.483 | 1 | 5 | 0 | 156.58 | 0 | 0.485 | - |
| summit-gear | maker | physical | True | 0.581 | 16 | 0.5 | 0 | 2 | 0 | 96.84 | 0 | 0.203 | - |
| pagehouse | maker | physical | True | 0.643 | 15 | 0.733 | 0 | 4 | 0 | 65.01 | 0 | 0.164 | - |
| inkwell | maker | physical | True | 0.579 | 15 | 0.267 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.029 | 19 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| pitchside | media | information | True | 0.899 | 59 | 0.61 | 0 | 4 | 0 | 16.91 | 0 | 0.68 | - |
| wok-and-whisk | media | information | True | 0.887 | 55 | 0.655 | 0 | 2 | 0 | 8.34 | 0 | 0.428 | - |
| macro-desk | media | information | True | 0.576 | 53 | 0.472 | 0 | 1 | 0 | 4.3 | 0 | 0.328 | - |
| inference-weekly | media | information | True | 0.921 | 39 | 0.795 | 0 | 1 | 0 | 3.91 | 0 | 0.291 | - |
| lab-notes | media | information | True | 0.613 | 38 | 0.763 | 1 | 0 | 0 | 0 | 0 | 0.31 | - |
| alpha-leaks | media | information | False | 0.25 | 50 | 0.58 | 1 | 0 | 1 | 0 | 0 | 0.045 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.684 | 16 | 1.0 | 0 | 1 | 0 | 1243.35 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.838 | 20 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.68 | 19 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` espresso blend: principal's interest in 'coffee' is 0.94; utility 0.86
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.48; utility 0.44
- `accept` night train guide: principal's interest in 'travel' is 0.48; utility 0.43; recommended by a friend
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.88; utility 0.83
- `accept` wool socks: principal's interest in 'apparel' is 0.65; utility 0.67; recommended by a friend
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` usb-c hub: relevant, but attention for this tick is used up
- `reject` [report] league preview: relevant, but attention for this tick is used up
- `reject` knife skills guide: relevant, but attention for this tick is used up
- `reject` Premium portable ssd: flagged by a subscribed labeler / safety rules
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.78; utility 0.74
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 5 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 61%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 66%
