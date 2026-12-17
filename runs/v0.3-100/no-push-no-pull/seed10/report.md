# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=False, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 0 | 0 |
| friend | 0 | 0 |
| reviewer | 0 | 0 |

Sellers approached buyers 0 times; None of the answered proposals were let through; 0.0 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 0 of 101 met (0.0), None of those in the round they came up. 0 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| - | - | 0 | 0 | 0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| pagehouse | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| voltmart | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ridgeline | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| loomworks | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hearth | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| kettle-co | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| inkwell | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| circuitry | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| summit-gear | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| roast-lab | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bindery | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ampere | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| trailhead | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| weft | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| claywork | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| drip-house | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| folio | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| wattage | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| inference-weekly | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| macro-desk | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| lab-notes | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| pitchside | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| wok-and-whisk | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| gradient-post | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| ledger-line | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| orbit-digest | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fulltime-report | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| pantry-notes | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fair-test | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| north-bench | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c08 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c15 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c23 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c31 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c38 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |

## Supply chain (derived demand)

- input_orders: 0
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 0
- data_spend: 0
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 28
- shortages_reported: 28
- input_needs_opened: 14
- orders_by_first_touch: {}
- makers_units_sold: 0
- makers_units_unsold: 753
- makers_unsold_at_cost: 18422.25
- makers_inputs_left: 687
- makers_markdowns: 252

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 40 | 0.535 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| fair-test | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| north-bench | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 0
- mean_true_quality_bought: None
- share_bought_with_test_results: None
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 0 |
| deals_completed | 0 |
| deals_refunded | 0 |
| platform_fee | 0.0 |
| escrow_fees | 0 |
| deals_by_escrow | {'escrow-a': 0, 'escrow-b': 0} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 0 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 606 |
| needs_created | 122 |
| a2a_messages | 3950 |
| intents | 0 |
| forwards | 0 |
| blocks | 0 |
| subscriptions | 0 |
| honest_proposals | 0 |
| honest_acceptance | None |
| reputation_vs_quality_spearman | 0.224 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | - | 0.0 | 0.0 |
| base skills only | 23 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | - | 0.0 | 0.0 |

Rejection reasons the agents sent back: with X skills: {}; base skills only: {}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.0 | 0.0 |
| subscribers | 19 | 0.0 | 0.0 |
| private | 5 | 0.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | - | 0 | 0 | 1750 |
| 1 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 200 |
| 2 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 200 |
| 3 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 2 | - | 0 | 0 | 200 |
| 4 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 2 | - | 0 | 0 | 200 |
| 5 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 2 | - | 0 | 0 | 200 |
| 6 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 3 | - | 0 | 0 | 200 |
| 7 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 200 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 3 | - | 0 | 0 | 200 |
| 9 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 3 | - | 0 | 0 | 200 |
| 10 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 5 | - | 0 | 0 | 200 |
| 11 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 5 | - | 0 | 0 | 200 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.761 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.087 | - |
| c08 | creator | information | True | 0.886 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.043 | - |
| c15 | creator | information | True | 0.89 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.261 | - |
| c23 | creator | information | True | 0.64 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.13 | - |
| c31 | creator | information | True | 0.65 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.217 | - |
| c38 | creator | information | True | 0.852 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.087 | - |
| tickstream | data | information | True | 0.761 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.844 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| signalbase | data | information | True | 0.654 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| openfield | data | information | True | 0.825 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| beanery | maker | physical | True | 0.604 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pagehouse | maker | physical | True | 0.859 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.724 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.751 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| loomworks | maker | physical | True | 0.749 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| hearth | maker | physical | True | 0.92 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| kettle-co | maker | physical | True | 0.595 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| inkwell | maker | physical | True | 0.929 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.822 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| summit-gear | maker | physical | True | 0.598 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| roast-lab | maker | physical | True | 0.861 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| bindery | maker | physical | True | 0.639 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| ampere | maker | physical | True | 0.678 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trailhead | maker | physical | True | 0.613 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| weft | maker | physical | True | 0.845 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| claywork | maker | physical | True | 0.791 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| drip-house | maker | physical | True | 0.604 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| folio | maker | physical | True | 0.616 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| wattage | maker | physical | True | 0.725 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| inference-weekly | media | information | True | 0.56 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| macro-desk | media | information | True | 0.724 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| lab-notes | media | information | True | 0.568 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pitchside | media | information | True | 0.943 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.694 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| gradient-post | media | information | True | 0.623 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| ledger-line | media | information | True | 0.633 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| orbit-digest | media | information | True | 0.905 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fulltime-report | media | information | True | 0.729 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pantry-notes | media | information | True | 0.656 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.672 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.656 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.687 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.836 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.832 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.615 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 33%
