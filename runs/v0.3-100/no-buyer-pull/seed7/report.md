# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 206 | 5676.75 |
| buyer-pull | 0 | 0 |
| friend | 62 | 1232.05 |
| reviewer | 0 | 0 |

Sellers approached buyers 3546 times; 0.43 of the answered proposals were let through; 17.2 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 72 of 113 met (0.637), 0.583 of those in the round they came up. 16 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 152 | 152 | 5289.57 |
| physical | supplier -> maker | 2 | 80 | 1286.4 |
| information | media -> person | 48 | 48 | 181.27 |
| information | creator -> person | 39 | 39 | 116.54 |
| information | data -> media | 27 | 27 | 35.02 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 102, 'media': 461, 'reviewer': 0, 'creator': 204}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 20 | 450.45 | 1 | 285.2 | 83 | 0 | 142.45 |
| pagehouse | maker | 10 | 157.46 | 0 | 0 | 53 | 0 | 36.46 |
| voltmart | maker | 19 | 1237.02 | 1 | 1001.2 | 70 | 0 | 296.52 |
| ridgeline | maker | 28 | 1012.27 | 0 | 0 | 132 | 0 | 261.52 |
| loomworks | maker | 1 | 36.39 | 0 | 0 | 31 | 0 | 11.64 |
| hearth | maker | 1 | 17.82 | 0 | 0 | 36 | 0 | 2.42 |
| kettle-co | maker | 8 | 193.39 | 0 | 0 | 95 | 0 | 50.94 |
| inkwell | maker | 9 | 150.34 | 0 | 0 | 59 | 0 | 41.44 |
| circuitry | maker | 4 | 254.03 | 0 | 0 | 61 | 0 | 56.03 |
| summit-gear | maker | 8 | 354.45 | 0 | 0 | 54 | 0 | 90.45 |
| roast-lab | maker | 4 | 76.56 | 0 | 0 | 36 | 0 | 14.96 |
| bindery | maker | 7 | 113.82 | 0 | 0 | 36 | 0 | 29.12 |
| ampere | maker | 4 | 253.28 | 0 | 0 | 63 | 0 | 55.28 |
| trailhead | maker | 6 | 278.04 | 0 | 0 | 56 | 0 | 80.04 |
| weft | maker | 0 | 0 | 0 | 0 | 21 | 0 | 0 |
| claywork | maker | 9 | 226.16 | 0 | 0 | 61 | 0 | 52.91 |
| drip-house | maker | 7 | 154.33 | 0 | 0 | 44 | 0 | 46.53 |
| folio | maker | 0 | 0 | 0 | 0 | 14 | 0 | 0 |
| wattage | maker | 7 | 260.35 | 0 | 0 | 106 | 0 | 65.1 |
| inference-weekly | media | 4 | 22.52 | 3 | 3.63 | 92 | 0 | - |
| macro-desk | media | 2 | 7.54 | 2 | 2.54 | 54 | 0 | - |
| lab-notes | media | 2 | 8.72 | 2 | 2.47 | 85 | 0 | - |
| pitchside | media | 9 | 25.04 | 2 | 2.26 | 95 | 0 | - |
| wok-and-whisk | media | 8 | 24.05 | 3 | 3.67 | 130 | 0 | - |
| gradient-post | media | 5 | 19.44 | 4 | 5.44 | 112 | 0 | - |
| ledger-line | media | 1 | 4.11 | 1 | 1.27 | 57 | 0 | - |
| orbit-digest | media | 9 | 25.57 | 4 | 5.74 | 82 | 0 | - |
| fulltime-report | media | 5 | 19.95 | 1 | 1.36 | 94 | 0 | - |
| pantry-notes | media | 3 | 15.16 | 5 | 6.64 | 51 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fair-test | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| north-bench | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 0 | 0 | 11 | 215.12 | 39 | 0 | - |
| c08 | creator | 8 | 26.08 | 12 | 203.93 | 76 | 0 | - |
| c15 | creator | 1 | 2.28 | 8 | 103.87 | 47 | 0 | - |
| c23 | creator | 7 | 14.21 | 0 | 0 | 64 | 0 | - |
| c31 | creator | 19 | 53.84 | 3 | 112.18 | 78 | 0 | - |
| c38 | creator | 4 | 13.81 | 3 | 52.37 | 72 | 0 | - |

## Supply chain (derived demand)

- input_orders: 29
- goods_lots: 2
- goods_units: 80
- goods_spend: 1286.4
- datasets_bought: 27
- data_spend: 35.02
- mean_discount_off_list: 0.1876
- quotes_compared_per_order: 1.0
- production_blocked: 8
- shortages_reported: 8
- input_needs_opened: 34
- orders_by_first_touch: {'seller-push': 29}
- makers_units_sold: 152
- makers_units_unsold: 719
- makers_unsold_at_cost: 17486.15
- makers_inputs_left: 649
- makers_markdowns: 242

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 36 | 0.491 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 26 | 0.383 |
| fair-test | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 26 | 0.383 |
| north-bench | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 26 | 0.383 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.8059
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 6908.8 |
| deals_completed | 268 |
| deals_refunded | 6 |
| platform_fee | 0.0 |
| escrow_fees | 40.97 |
| deals_by_escrow | {'escrow-a': 175, 'escrow-b': 93} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 44.64 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 654 |
| needs_created | 140 |
| a2a_messages | 15873 |
| intents | 0 |
| forwards | 1025 |
| blocks | 74 |
| subscriptions | 245 |
| honest_proposals | 2742 |
| honest_acceptance | 0.5399 |
| reputation_vs_quality_spearman | 0.534 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.6107 | 0.7556 | 0.0122 | 3.26 | 0.645 | 0.0 | 5.96 | 79.0 |
| base skills only | 23 | 0.6095 | 0.7331 | 0.0183 | 2.58 | 0.627 | 0.0 | 4.43 | 49.09 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 5, 'off-topic': 5, 'attention-budget': 614, 'unsafe': 105, 'too-expensive': 50, 'blocked': 1}; base skills only: {'off-topic': 12, 'disliked-category': 11, 'attention-budget': 391, 'too-expensive': 43, 'not-shippable': 5, 'unsafe': 69, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.901 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.816 | 105.1 |
| subscribers | 19 | 0.64 | 27.6 |
| private | 5 | 0.0 | 7.6 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2 | 2 / 0 / 0 / 0 | 1 | 0 | 0 | 1.0 | 42 | 39 | 1981 |
| 1 | 16 | 16 / 0 / 0 / 0 | 3 | 0 | 1 | 0.5241 | 320 | 60 | 1327 |
| 2 | 32 | 24 / 0 / 8 / 0 | 5 | 0 | 0 | 0.4951 | 316 | 60 | 1562 |
| 3 | 27 | 22 / 0 / 5 / 0 | 3 | 0 | 0 | 0.4625 | 308 | 60 | 1489 |
| 4 | 24 | 20 / 0 / 4 / 0 | 0 | 0 | 0 | 0.4773 | 312 | 60 | 1466 |
| 5 | 36 | 24 / 0 / 12 / 0 | 3 | 0 | 0 | 0.5215 | 305 | 60 | 1610 |
| 6 | 13 | 9 / 0 / 4 / 0 | 3 | 0 | 0 | 0.8657 | 67 | 60 | 708 |
| 7 | 5 | 1 / 0 / 4 / 0 | 0 | 0 | 2 | 0.82 | 50 | 60 | 504 |
| 8 | 5 | 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8438 | 32 | 60 | 420 |
| 9 | 38 | 33 / 0 / 5 / 0 | 4 | 0 | 1 | 0.543 | 344 | 60 | 1686 |
| 10 | 31 | 22 / 0 / 9 / 0 | 4 | 0 | 2 | 0.5123 | 337 | 60 | 1520 |
| 11 | 39 | 28 / 0 / 11 / 0 | 2 | 0 | 1 | 0.5738 | 309 | 60 | 1600 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c31 | creator | information | True | 0.722 | 78 | 0.615 | 0 | 19 | 0 | 53.84 | 0 | 0.671 | - |
| c08 | creator | information | True | 0.646 | 76 | 0.618 | 0 | 8 | 0 | 26.08 | 0 | 0.623 | - |
| c23 | creator | information | True | 0.596 | 64 | 0.641 | 1 | 7 | 0 | 14.21 | 0 | 0.308 | - |
| c38 | creator | information | True | 0.604 | 72 | 0.486 | 0 | 4 | 0 | 13.81 | 0 | 0.459 | - |
| c15 | creator | information | True | 0.661 | 47 | 0.362 | 1 | 1 | 0 | 2.28 | 0 | 0.259 | - |
| c00 | creator | information | True | 0.647 | 39 | 0.41 | 1 | 0 | 0 | 0 | 0 | 0.44 | - |
| signalbase | data | information | True | 0.739 | 32 | 0.938 | 0 | 15 | 0 | 19.74 | 0 | 0.873 | - |
| tickstream | data | information | True | 0.644 | 34 | 1.0 | 0 | 9 | 0 | 11.04 | 0 | 0.935 | - |
| fieldwire | data | information | True | 0.905 | 37 | 0.929 | 0 | 2 | 0 | 2.79 | 0 | 0.467 | - |
| openfield | data | information | True | 0.667 | 24 | 0.619 | 0 | 1 | 0 | 1.18 | 0 | 0.138 | - |
| voltmart | maker | physical | True | 0.822 | 70 | 0.464 | 2 | 19 | 0 | 1237.02 | 0 | 0.997 | - |
| ridgeline | maker | physical | True | 0.919 | 132 | 0.756 | 1 | 28 | 0 | 1012.27 | 0 | 0.92 | - |
| beanery | maker | physical | True | 0.783 | 83 | 0.63 | 0 | 20 | 0 | 450.45 | 0 | 0.838 | - |
| summit-gear | maker | physical | True | 0.587 | 54 | 0.635 | 1 | 8 | 0 | 354.45 | 0 | 0.461 | - |
| trailhead | maker | physical | True | 0.574 | 56 | 0.642 | 0 | 6 | 0 | 278.04 | 0 | 0.43 | - |
| wattage | maker | physical | True | 0.744 | 106 | 0.26 | 5 | 7 | 0 | 260.35 | 0 | 0.4 | - |
| circuitry | maker | physical | True | 0.69 | 61 | 0.233 | 3 | 4 | 0 | 254.03 | 0 | 0.299 | - |
| ampere | maker | physical | True | 0.926 | 63 | 0.279 | 2 | 4 | 0 | 253.28 | 0 | 0.418 | - |
| claywork | maker | physical | True | 0.711 | 61 | 0.541 | 0 | 9 | 0 | 226.16 | 0 | 0.46 | - |
| kettle-co | maker | physical | True | 0.687 | 95 | 0.382 | 4 | 8 | 0 | 193.39 | 0 | 0.516 | - |
| pagehouse | maker | physical | True | 0.835 | 53 | 0.588 | 1 | 10 | 0 | 157.46 | 0 | 0.612 | - |
| drip-house | maker | physical | True | 0.833 | 44 | 0.39 | 2 | 7 | 0 | 154.33 | 0 | 0.423 | - |
| inkwell | maker | physical | True | 0.773 | 59 | 0.509 | 1 | 9 | 0 | 150.34 | 0 | 0.458 | - |
| bindery | maker | physical | True | 0.664 | 36 | 0.571 | 1 | 7 | 0 | 113.82 | 0 | 0.252 | - |
| roast-lab | maker | physical | True | 0.842 | 36 | 0.457 | 1 | 4 | 0 | 76.56 | 0 | 0.254 | - |
| loomworks | maker | physical | True | 0.583 | 31 | 0.345 | 1 | 1 | 0 | 36.39 | 0 | 0.059 | - |
| hearth | maker | physical | True | 0.665 | 36 | 0.167 | 2 | 1 | 0 | 17.82 | 0 | 0.057 | - |
| weft | maker | physical | True | 0.706 | 21 | 0.0 | 3 | 0 | 0 | 0 | 0 | 0.0 | - |
| folio | maker | physical | True | 0.583 | 14 | 0.071 | 1 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 699 | 0.027 | 30 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| orbit-digest | media | information | True | 0.846 | 82 | 0.646 | 0 | 9 | 0 | 25.57 | 0 | 0.592 | - |
| pitchside | media | information | True | 0.796 | 95 | 0.505 | 0 | 9 | 0 | 25.04 | 0 | 0.529 | - |
| wok-and-whisk | media | information | True | 0.791 | 130 | 0.477 | 0 | 8 | 0 | 24.05 | 0 | 0.565 | - |
| inference-weekly | media | information | True | 0.615 | 92 | 0.516 | 0 | 4 | 0 | 22.52 | 0 | 0.409 | - |
| fulltime-report | media | information | True | 0.632 | 94 | 0.521 | 1 | 5 | 0 | 19.95 | 0 | 0.426 | - |
| gradient-post | media | information | True | 0.947 | 112 | 0.5 | 0 | 5 | 0 | 19.44 | 0 | 0.559 | - |
| pantry-notes | media | information | True | 0.609 | 51 | 0.52 | 1 | 3 | 0 | 15.16 | 0 | 0.275 | - |
| lab-notes | media | information | True | 0.795 | 85 | 0.357 | 0 | 2 | 0 | 8.72 | 0 | 0.388 | - |
| macro-desk | media | information | True | 0.591 | 54 | 0.574 | 0 | 2 | 0 | 7.54 | 0 | 0.236 | - |
| ledger-line | media | information | True | 0.675 | 57 | 0.509 | 1 | 1 | 0 | 4.11 | 0 | 0.137 | - |
| alpha-leaks | media | information | False | 0.25 | 105 | 0.286 | 2 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 34 | 0.912 | 0 | 1 | 0 | 996.19 | 0 | 0.962 | - |
| highland-coop | supplier | physical | True | 0.802 | 44 | 0.75 | 0 | 1 | 0 | 283.77 | 0 | 0.815 | - |
| terra-agri | supplier | physical | True | 0.625 | 44 | 0.955 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 28 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.678 | 42 | 0.81 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.616 | 27 | 0.963 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 23 | 0.261 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.886 | 34 | 0.471 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] night train guide: principal's interest in 'travel' is 0.53; utility 0.49; recommended by a friend
- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.53; utility 0.49; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` knife skills guide: principal's interest in 'cooking' is 0.86; utility 0.87; recommended by a friend
- `accept` [report] Kyoto on a budget: principal's interest in 'travel' is 0.72; utility 0.72; recommended by a friend
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.72; utility 0.68
- `reject` rates outlook: relevant, but attention for this tick is used up
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` commodities note: relevant, but attention for this tick is used up
- `accept` battery chemistry: principal's interest in 'science' is 0.92; utility 0.87
- `accept` battery chemistry: principal's interest in 'science' is 0.91; utility 0.86
- `accept` fusion progress recap: principal's interest in 'science' is 0.92; utility 0.87
- `produce` coffee: 10 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.78 vs limit 20.02
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 11 agents interested in electronics, 10 not reached yet, 0 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 30.8 vs limit 53.6
