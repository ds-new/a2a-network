# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=False, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 0 | 0 |
| friend | 0 | 0 |
| reviewer | 0 | 0 |

Sellers approached buyers 0 times; None of the answered proposals were let through; 0.0 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 0 of 61 met (0.0), None of those in the round they came up. 0 of 21 agents with both drives both sold and bought.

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
| inference-weekly | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| macro-desk | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| lab-notes | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| pitchside | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| wok-and-whisk | media | 0 | 0 | 0 | 0 | 0 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c08 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c16 | creator | 0 | 0 | 0 | 0 | 0 | 0 | - |

## Supply chain (derived demand)

- input_orders: 0
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 0
- data_spend: 0
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 15
- shortages_reported: 15
- input_needs_opened: 7
- orders_by_first_touch: {}
- makers_units_sold: 0
- makers_units_unsold: 412
- makers_unsold_at_cost: 10503.9
- makers_inputs_left: 368
- makers_markdowns: 144

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 21 | 0.537 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 19 | 0.496 |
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
| offers_published | 341 |
| needs_created | 73 |
| a2a_messages | 2155 |
| intents | 0 |
| forwards | 0 |
| blocks | 0 |
| subscriptions | 0 |
| honest_proposals | 0 |
| honest_acceptance | None |
| reputation_vs_quality_spearman | -0.039 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | - | 0.0 | 0.0 |
| base skills only | 12 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | - | 0.0 | 0.0 |

Rejection reasons the agents sent back: with X skills: {}; base skills only: {}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.884 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.0 | 0.0 |
| subscribers | 8 | 0.0 | 0.0 |
| private | 3 | 0.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | - | 0 | 0 | 923 |
| 1 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | - | 0 | 0 | 112 |
| 2 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 112 |
| 3 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | - | 0 | 0 | 112 |
| 4 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | - | 0 | 0 | 112 |
| 5 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 112 |
| 6 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 112 |
| 7 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 2 | - | 0 | 0 | 112 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 112 |
| 9 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | - | 0 | 0 | 112 |
| 10 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 3 | - | 0 | 0 | 112 |
| 11 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 5 | - | 0 | 0 | 112 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.755 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.333 | - |
| c08 | creator | information | True | 0.657 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.167 | - |
| c16 | creator | information | True | 0.793 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.083 | - |
| tickstream | data | information | True | 0.641 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.796 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| beanery | maker | physical | True | 0.812 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pagehouse | maker | physical | True | 0.574 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.861 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.806 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| loomworks | maker | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| hearth | maker | physical | True | 0.853 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| kettle-co | maker | physical | True | 0.593 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| inkwell | maker | physical | True | 0.635 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.942 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| summit-gear | maker | physical | True | 0.629 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| inference-weekly | media | information | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| macro-desk | media | information | True | 0.807 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| lab-notes | media | information | True | 0.55 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pitchside | media | information | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.567 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.763 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.633 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.615 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
