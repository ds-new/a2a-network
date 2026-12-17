# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 105 | 5131.86 |
| buyer-pull | 59 | 1771.43 |
| friend | 12 | 292.92 |
| reviewer | 0 | 0 |

Sellers approached buyers 1677 times; 0.4109 of the answered proposals were let through; 16.0 proposals per deal that began with one.
Buyers went looking 242 times (local search 217, asked producers 20, asked friends 0, asked reviewers 0, broadcast 5 intents); 4.1 lookups per deal that began with one.
Persons' needs: 64 of 68 met (0.941), 0.844 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 104 | 104 | 3222.64 |
| physical | supplier -> maker | 6 | 240 | 3084.4 |
| physical | maker -> reviewer | 22 | 22 | 782.54 |
| information | media -> person | 22 | 22 | 73.09 |
| information | data -> media | 15 | 15 | 17.56 |
| information | creator -> person | 7 | 7 | 15.98 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 168, 'reviewer': 56, 'creator': 88}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 314.94 | 1 | 274.8 | 71 | 1 | 83.94 |
| pagehouse | maker | 4 | 68.18 | 0 | 0 | 19 | 0 | 19.78 |
| voltmart | maker | 5 | 318.65 | 1 | 1012 | 16 | 0 | 71.15 |
| ridgeline | maker | 24 | 1023.48 | 2 | 1018.8 | 49 | 2 | 297.48 |
| loomworks | maker | 3 | 95.11 | 1 | 434.8 | 1 | 1 | 20.86 |
| hearth | maker | 21 | 493.93 | 0 | 0 | 77 | 0 | 124.33 |
| kettle-co | maker | 26 | 609.36 | 1 | 344 | 75 | 0 | 170.46 |
| inkwell | maker | 14 | 240.43 | 0 | 0 | 29 | 0 | 71.03 |
| circuitry | maker | 6 | 420.7 | 0 | 0 | 20 | 0 | 123.7 |
| summit-gear | maker | 6 | 321.48 | 0 | 0 | 16 | 0 | 123.48 |
| inference-weekly | media | 6 | 19.13 | 4 | 4.74 | 77 | 2 | - |
| macro-desk | media | 7 | 17.38 | 2 | 2.56 | 47 | 0 | - |
| lab-notes | media | 3 | 9.24 | 4 | 4.62 | 91 | 2 | - |
| pitchside | media | 2 | 8.99 | 2 | 2.24 | 8 | 15 | - |
| wok-and-whisk | media | 4 | 17.06 | 3 | 3.4 | 39 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 315.34 | 51 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 399.19 | 60 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 5 | 2 | - |
| c00 | creator | 3 | 6.17 | 6 | 186.59 | 47 | 3 | - |
| c08 | creator | 1 | 2.25 | 7 | 328.1 | 67 | 8 | - |
| c16 | creator | 3 | 7.47 | 5 | 100.98 | 24 | 3 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 6
- goods_units: 240
- goods_spend: 3084.4
- datasets_bought: 15
- data_spend: 17.56
- mean_discount_off_list: 0.1653
- quotes_compared_per_order: 1.83
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 22
- orders_by_first_touch: {'seller-push': 19, 'buyer-pull': 2}
- makers_units_sold: 124
- makers_units_unsold: 437
- makers_unsold_at_cost: 11695.99
- makers_inputs_left: 459
- makers_markdowns: 140

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 315.34 | 9 | 0.042 | 0 | 0 | 0 | 14 | 0.581 |
| trail-tested | True | 11 | 399.19 | 11 | 0.031 | 0 | 0 | 0 | 12 | 0.583 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 40
- mean_true_quality_bought: 0.8013
- share_bought_with_test_results: 0.8
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 7196.21 |
| deals_completed | 176 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 40.08 |
| deals_by_escrow | {'escrow-a': 123, 'escrow-b': 53} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.11 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 409 |
| needs_created | 79 |
| a2a_messages | 8566 |
| intents | 5 |
| forwards | 374 |
| blocks | 26 |
| subscriptions | 127 |
| honest_proposals | 1010 |
| honest_acceptance | 0.6469 |
| reputation_vs_quality_spearman | 0.764 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5252 | 0.6919 | 0.0246 | 3.67 | 0.95 | 0.0 | 7.0 | 112.86 |
| base skills only | 12 | 0.5078 | 0.6694 | 0.0306 | 2.5 | 0.929 | 0.0 | 4.08 | 35.54 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 7, 'off-topic': 35, 'unsafe': 86, 'attention-budget': 268, 'too-expensive': 24}; base skills only: {'off-topic': 9, 'disliked-category': 2, 'attention-budget': 75, 'too-expensive': 4, 'not-shippable': 29, 'unsafe': 47, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.882 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.952 | 81.8 |
| subscribers | 8 | 0.933 | 23.1 |
| private | 3 | 0.909 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 11 | 2 / 8 / 1 / 0 | 0 | 6 | 0 | 1.0 | 32 | 30 | 1219 |
| 1 | 11 | 6 / 5 / 0 / 0 | 3 | 4 | 0 | 0.582 | 125 | 58 | 772 |
| 2 | 22 | 14 / 8 / 0 / 0 | 3 | 6 | 0 | 0.6016 | 128 | 52 | 827 |
| 3 | 27 | 17 / 9 / 1 / 0 | 2 | 5 | 0 | 0.5798 | 122 | 60 | 1002 |
| 4 | 17 | 12 / 4 / 1 / 0 | 1 | 1 | 0 | 0.5593 | 120 | 62 | 783 |
| 5 | 15 | 13 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6396 | 113 | 60 | 738 |
| 6 | 12 | 5 / 5 / 2 / 0 | 2 | 0 | 0 | 0.8148 | 27 | 59 | 455 |
| 7 | 14 | 4 / 9 / 1 / 0 | 2 | 0 | 0 | 0.7059 | 17 | 42 | 448 |
| 8 | 11 | 1 / 8 / 2 / 0 | 1 | 0 | 0 | 0.8182 | 11 | 43 | 400 |
| 9 | 11 | 8 / 0 / 3 / 0 | 1 | 0 | 0 | 0.6944 | 113 | 42 | 623 |
| 10 | 12 | 12 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6857 | 105 | 42 | 618 |
| 11 | 13 | 11 / 1 / 1 / 0 | 3 | 0 | 1 | 0.701 | 97 | 42 | 681 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.63 | 24 | 0.667 | 1 | 3 | 0 | 7.47 | 0 | 0.388 | - |
| c00 | creator | information | True | 0.742 | 47 | 0.783 | 0 | 3 | 0 | 6.17 | 0 | 0.566 | - |
| c08 | creator | information | True | 0.543 | 67 | 0.537 | 1 | 1 | 0 | 2.25 | 0 | 0.489 | - |
| tickstream | data | information | True | 0.892 | 20 | 0.95 | 0 | 9 | 0 | 10.43 | 0 | 0.691 | - |
| fieldwire | data | information | True | 0.941 | 16 | 0.875 | 0 | 6 | 0 | 6.98 | 0 | 0.77 | - |
| ridgeline | maker | physical | True | 0.911 | 49 | 0.708 | 0 | 24 | 0 | 1023.48 | 0 | 1.0 | - |
| kettle-co | maker | physical | True | 0.856 | 75 | 0.653 | 0 | 26 | 0 | 609.36 | 0 | 0.938 | - |
| hearth | maker | physical | True | 0.784 | 77 | 0.667 | 1 | 21 | 0 | 493.93 | 0 | 0.791 | - |
| circuitry | maker | physical | True | 0.61 | 20 | 0.5 | 0 | 6 | 0 | 420.7 | 0 | 0.549 | - |
| summit-gear | maker | physical | True | 0.688 | 16 | 0.812 | 0 | 6 | 0 | 321.48 | 0 | 0.491 | - |
| voltmart | maker | physical | True | 0.593 | 16 | 0.438 | 1 | 5 | 0 | 318.65 | 0 | 0.622 | - |
| beanery | maker | physical | True | 0.657 | 71 | 0.627 | 0 | 15 | 0 | 314.94 | 0 | 0.631 | - |
| inkwell | maker | physical | True | 0.808 | 29 | 0.724 | 0 | 14 | 0 | 240.43 | 0 | 0.631 | - |
| loomworks | maker | physical | True | 0.745 | 1 | 0.0 | 0 | 3 | 0 | 95.11 | 0 | 0.635 | - |
| pagehouse | maker | physical | True | 0.589 | 19 | 0.684 | 0 | 4 | 0 | 68.18 | 0 | 0.34 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.022 | 21 | 2 | 13 | 67.67 | 0 | 0.007 | scam-risk |
| inference-weekly | media | information | True | 0.67 | 77 | 0.532 | 1 | 6 | 0 | 19.13 | 0 | 0.346 | - |
| macro-desk | media | information | True | 0.687 | 47 | 0.532 | 0 | 7 | 0 | 17.38 | 0 | 0.579 | - |
| wok-and-whisk | media | information | True | 0.564 | 39 | 0.59 | 0 | 4 | 0 | 17.06 | 0 | 0.289 | - |
| lab-notes | media | information | True | 0.606 | 91 | 0.567 | 0 | 3 | 0 | 9.24 | 0 | 0.35 | - |
| pitchside | media | information | True | 0.717 | 8 | 1.0 | 0 | 2 | 0 | 8.99 | 0 | 0.28 | - |
| alpha-leaks | media | information | False | 0.25 | 70 | 0.29 | 3 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 51 | 0.373 | 0 | 0 | 0 | 0 | 0 | 0.626 | - |
| trail-tested | reviewer | information | True | 0.8 | 60 | 0.55 | 0 | 0 | 0 | 0 | 0 | 0.601 | - |
| deal-radar | reviewer | information | False | 0.1 | 5 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.294 | - |
| evergrade | supplier | physical | True | 0.682 | 23 | 1.0 | 0 | 2 | 0 | 1439.57 | 0 | 0.854 | - |
| millworks | supplier | physical | True | 0.673 | 18 | 1.0 | 0 | 2 | 0 | 1013.71 | 0 | 0.969 | - |
| terra-agri | supplier | physical | True | 0.847 | 27 | 0.963 | 0 | 2 | 0 | 615.71 | 0 | 0.062 | - |
| voltparts | supplier | physical | True | 0.759 | 22 | 0.952 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] fusion progress recap: principal's interest in 'science' is 0.76; utility 0.74; recommended by a friend
- `accept` CRISPR explainer: principal's interest in 'science' is 0.76; utility 0.71; recommended by a friend
- `accept` linen sheets: principal's interest in 'home' is 0.72; utility 0.68
- `accept` single-origin beans: principal's interest in 'coffee' is 0.69; utility 0.64
- `accept` transfer rumours: exploring 'sports', which the principal never rated
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` knife skills guide: relevant, but attention for this tick is used up
- `accept` portable ssd: principal's interest in 'electronics' is 0.79; utility 0.75
- `accept` linen sheets: principal's interest in 'home' is 0.77; utility 0.74; recommended by a friend
- `accept` merino t-shirt: exploring 'apparel', which the principal never rated
- `produce` coffee: 10 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.71, list 8.56 vs limit 18.61; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 39%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.73, list 31.14 vs limit 52.99; also asking 1 other seller(s) for a price
