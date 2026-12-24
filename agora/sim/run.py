"""Run the agent-network simulation.

    python -m agora.sim.run                              # 56 agents, a week (21 rounds)
    python -m agora.sim.run --agents 100                 # every role scaled in proportion to 100 agents in all
    python -m agora.sim.run --seeds 5                    # repeat with 5 seeds, report mean and sd
    python -m agora.sim.run --transport http             # one HTTP server per agent, over real sockets
    AGORA_LLM_BASE_URL=... python -m agora.sim.run --llm 0.5   # half of the persons and makers decide with a model

The same seed gives the same report, down to the last digit, on any machine with the same numpy. Not so with
``--transport http``: there the operating system decides whose message arrives first.

Comparisons (each turns one part of the first principle off):

    --no-seller-push     nobody approaches anybody: sellers publish and answer, never propose
    --no-publishing      offers are not passed on from agent to agent: a seller shows them to who asks, and to whom it approaches
    --no-buyer-pull      nobody goes looking: buyers only react to what reaches them
    --no-browse          buyers go looking for what was asked for, and for nothing else
    --no-evidence        buyers ignore test reports
    --no-compare         one seller per need, no second price
    --platform           a central platform between persons and sellers (the baseline, see sim/platform.py)
    --classic            the v0.3 economy: full shelves, no budgets, every fake recognized
    --v02-economy        the v0.2 population: no suppliers, data vendors, reviewers or creators
    --wash N             the counterfeit seller opens with N invented customers
"""

from __future__ import annotations

import argparse
import asyncio
import gc
import json
import statistics
import sys
import time
from pathlib import Path

from .words import a_model_answers
from .world import SimConfig, World

GROUP_NAMES = {"x": "with X skills", "no_x": "base skills only"}
TOUCHES = ("seller-push", "buyer-pull", "friend", "reviewer", "platform")


def _fmt_round(s: dict) -> str:
    g = s["groups"]
    x, n = g.get("x", {}), g.get("no_x", {})
    acc = s["honest_acceptance"]
    first = s["deals_by_first_touch"]
    return (f"round {s['round']:>2} | deals {s['deals']:>3} (push {first.get('seller-push', 0)}, pull {first.get('buyer-pull', 0)}, "
            f"friend {first.get('friend', 0)}, reviewer {first.get('reviewer', 0)})"
            f" | inputs {s['input_orders']} samples {s['samples_bought']} blocked {s['production_blocked']}"
            f" | liked X {x.get('positive_rate', 0):.2f} / base {n.get('positive_rate', 0):.2f}"
            f" | acceptance {acc if acc is None else f'{acc:.2f}'} ({s['honest_proposals']} sent)"
            f" | spam {s['spam_proposals']} | msgs {s['a2a_messages']}")


def unanswered(rep: dict) -> str:
    m = rep.get("models", {})
    lost = m.get("readings_failed", 0) + m.get("fallbacks", 0)
    return f"\n{lost} of {m['calls']} questions to the model were not answered. Until one is, an agent goes by its rules.\n" if lost else ""


def _table(header: list[str], rows: list[list]) -> list[str]:
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header),
            *["| " + " | ".join("-" if v is None else str(v) for v in row) + " |" for row in rows]]


def markdown(rep: dict) -> str:
    t, fp = rep["totals"], rep["first_principle"]
    cfg = rep["config"]
    L = ["# Agora agent-network simulation report", "",
         f"{rep['agents']} agents, {cfg['rounds']} rounds, transport `{cfg['transport']}`, seed {cfg['seed']}. "
         f"Switches: seller_push={cfg['seller_push']}, news_only={cfg['news_only']}, private_prices={cfg['private_prices']}, publish={cfg['publish']}, buyer_pull={cfg['buyer_pull']}, browse={cfg['browse']}, "
         f"evidence={cfg['evidence']}, "
         f"compare_quotes={cfg['compare_quotes']}.", "",
         "## The first principle: who set each deal in motion", ""]
    L += _table(["first touch", "deals", "value"],
                [[k, fp["deals_by_first_touch"].get(k, 0), fp["gmv_by_first_touch"].get(k, 0)] for k in TOUCHES])
    si, bi, nd = fp["seller_initiative"], fp["buyer_initiative"], fp["needs"]
    L += ["", f"Sellers approached buyers {si['proposals_sent']} times; {si['acceptance']} of the answered proposals were "
          f"let through; {si['proposals_per_deal_it_started']} proposals per deal that began with one.",
          f"Buyers went looking {sum(v for k, v in bi.items() if k != 'lookups_per_deal_it_started')} times "
          f"(local search {bi.get('search_local', 0) + bi.get('x_retrieve', 0)}, asked producers {bi.get('query_producers', 0)}, "
          f"asked friends {bi.get('ask_peers', 0)}, asked reviewers {bi.get('ask_reviewers', 0)}, broadcast {bi.get('intents', 0)} intents); "
          f"{bi['lookups_per_deal_it_started']} lookups per deal that began with one.",
          f"Persons' needs: {nd['met']} of {nd['created']} met ({nd['fulfilment']}), {nd['met_in_the_same_round']} of those in the round they came up. "
          f"{fp['agents_that_both_sold_and_bought']} of {fp['agents_with_both_drives']} agents with both drives both sold and bought.",
          "", "## Goods and information, produced and consumed", ""]
    rows = []
    for kind in ("physical", "information"):
        for flow, d in sorted(rep["quadrants"][kind].items(), key=lambda kv: -kv[1]["amount"]):
            rows.append([kind, flow, d["deals"], d["units"], d["amount"]])
    rows = rows or [["-", "-", 0, 0, 0]]
    L += _table(["kind", "seller -> buyer", "deals", "units", "value"], rows)
    L += ["", f"Information proposals that buyers' agents let through (most information is free and is read, not bought), "
          f"by kind of author: {rep['quadrants']['information_proposals_let_through']}.",
          "", "## Agents with both drives", ""]
    L += _table(["agent", "role", "sold (deals)", "revenue", "bought (deals)", "spend", "proposals sent", "lookups", "margin on goods sold"],
                [[b["name"], b["role"], b["sold_deals"], b["sold_revenue"], b["bought_deals"], b["bought_spend"],
                  b["proposals_sent"], b["lookups"], b.get("gross_margin_on_goods_sold")] for b in rep["both_drives"]])
    sc = rep["supply_chain"]
    L += ["", "## Supply chain (derived demand)", "", *[f"- {k}: {v}" for k, v in sc.items()],
          "", "## Reviewers and evidence", ""]
    rv = rep["reviewers"]
    L += _table(["reviewer", "honest", "samples", "spend", "reports", "mean abs error", "asked", "referral income",
                 "sales referred", "relied on by", "mean weight"],
                [[r["name"], r["honest"], r["samples_bought"], r["sample_spend"], r["reports"], r["mean_abs_error"],
                  r["asked_for_evidence"], r["referral_income"], r["sales_it_referred"], r["relied_on_by"],
                  r["mean_weight_among_persons"]] for r in rv["reviewers"]])
    L += ["", *[f"- {k}: {v}" for k, v in rv.items() if k != "reviewers"],
          "", "## Totals", "", "| metric | value |", "|---|---|",
          *[f"| {k} | {v} |" for k, v in t.items()],
          f"| reputation_vs_quality_spearman | {rep['reputation_vs_quality_spearman']} |", "",
          "## Persons' agents: with vs without X's ranking stack as skills", ""]
    L += _table(["group", "persons", "relevance of shown", "liked", "scam share", "shown/tick", "need fulfilment",
                 "hours to fulfil", "purchases/person", "surplus/person"],
                [[GROUP_NAMES[g], d["consumers"], d["mean_relevance"], d["positive_rate"], d["scam_share"],
                  d["shown_per_consumer_tick"], d["need_fulfilment"], d["hours_to_fulfil"], d["purchases_per_consumer"],
                  d["surplus_per_consumer"]] for g, d in rep["groups"].items()])
    L += ["", "Rejection reasons the agents sent back: " +
          "; ".join(f"{GROUP_NAMES[g]}: {d['reject_reasons']}" for g, d in rep["groups"].items()), "",
          "## Preference learning", "",
          f"Spearman correlation between a person's true tastes over 12 categories and the agent's profile: "
          f"{rep['preference_learning']['spearman_learned']} after learning vs "
          f"{rep['preference_learning']['spearman_stated_only']} from stated preferences alone.", "",
          "## Disclosure", ""]
    L += _table(["disclosure", "persons", "need fulfilment", "proposals received/person"],
                [[disc, d["consumers"], d["need_fulfilment"], d["proposals_received_per_consumer"]]
                 for disc, d in rep["by_disclosure"].items()])
    L += ["", "## By round", ""]
    L += _table(["round", "deals", "first touch push / pull / friend / reviewer", "input orders", "samples",
                 "production blocked", "honest acceptance", "honest proposals", "spam proposals", "A2A messages"],
                [[s["round"], s["deals"], " / ".join(str(s["deals_by_first_touch"].get(k, 0)) for k in TOUCHES),
                  s["input_orders"], s["samples_bought"], s["production_blocked"], s["honest_acceptance"],
                  s["honest_proposals"], s["spam_proposals"], s["a2a_messages"]] for s in rep["rounds"]])
    L += ["", "## Sellers", ""]
    L += _table(["seller", "role", "kind", "honest", "quality", "proposals", "acceptance", "blocked by", "sales",
                 "refunds", "revenue", "made to order", "reputation", "labels"],
                [[m["name"], m["role"], m["kind"], m["honest"], m["true_quality"], m["proposals"], m["acceptance"],
                  m["blocked_by"], m["sales"], m["refunds"], m["revenue"], m["made_to_order"], m["reputation"],
                  ", ".join(m["labels"]) or "-"] for m in sorted(rep["merchants"], key=lambda m: (m["role"], -(m["revenue"] or 0)))])
    L += ["", "## Sample decisions (with the reasons agents recorded)", ""]
    for e in rep["decision_examples"]:
        L.append(f"- `{e['action']}` {e.get('title') or e.get('target', '')}: {e['reason']}")
    return "\n".join(L) + "\n"


async def run_world(cfg: SimConfig, out_dir: Path, verbose: bool = True) -> dict:
    # what a large population keeps lives long: going through all of it for garbage after every few thousand
    # allocations, as is the default, takes a tenth of the time
    gc.set_threshold(100_000, 20, 50)
    world = World(cfg)
    t0 = time.time()
    await world.setup()
    if verbose:
        print(f"started {len(world.agents)} agents ({cfg.transport}) in {time.time() - t0:.1f}s: "
              f"{len(world.sellers)} sell drives, {len(world.buy_faces)} buy drives, {len(world.both)} agents with both")
    try:
        for r in range(cfg.rounds):
            stats = await world.run_round(r)
            if verbose:
                print(_fmt_round(stats), flush=True)
        await world.wind_up()
        report = world.report()
    finally:
        await world.close()
    report["wall_seconds"] = round(time.time() - t0, 1)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False, default=str))
    (out_dir / "report.md").write_text(markdown(report))
    return report


def headline(rep: dict) -> dict:
    """The numbers compared across seeds and across comparisons."""
    fp, rv, sc, t = rep["first_principle"], rep["reviewers"], rep["supply_chain"], rep["totals"]
    first = fp["deals_by_first_touch"]
    out = {
        "deals": fp["deals"], "gmv": t["gmv"],
        "deals_first_seller_push": first.get("seller-push", 0), "deals_first_buyer_pull": first.get("buyer-pull", 0),
        "deals_first_friend": first.get("friend", 0), "deals_first_reviewer": first.get("reviewer", 0),
        "need_fulfilment": fp["needs"]["fulfilment"], "needs_met_in_the_same_round": fp["needs"]["met_in_the_same_round"],
        "persons_surplus": fp["persons_surplus"],
        "proposals_sent": fp["seller_initiative"]["proposals_sent"], "proposal_acceptance": fp["seller_initiative"]["acceptance"],
        "a2a_messages": t["a2a_messages"], "deals_refunded": t["deals_refunded"],
        "paid_out_to_bad_actors": t["paid_out_to_bad_actors"],
        "input_orders": sc["input_orders"], "production_blocked": sc["production_blocked"],
        "input_discount_off_list": sc["mean_discount_off_list"],
        "makers_units_sold": sc["makers_units_sold"], "makers_units_unsold": sc["makers_units_unsold"],
        "makers_unsold_at_cost": sc["makers_unsold_at_cost"], "makers_markdowns": sc["makers_markdowns"],
        "production_blocked_makers": sc["production_blocked_makers"],
        "persons_surplus_from_needs": fp["persons_surplus_from_needs"],
        "persons_surplus_from_browsing": fp["persons_surplus_from_browsing"], "persons_spent": fp["persons_spent"],
        "platform_income": t["platform_income"], "referral_payouts": t["referral_payouts"],
        "needs_paid_over_list": rep["prices"]["needs_paid_over_list"],
        "share_with_several_quotes": rep["prices"]["share_with_several_quotes"],
        **{f"welfare.{k}": v for k, v in rep["welfare"].items()},
        **{f"safety.{k}": v for k, v in rep["safety"].items()},
        **{f"people.{k}": v for k, v in rep["people"].items()},
        **{f"network.{k}": rep["network"][k] for k in ("a2a_messages_per_agent_round", "kilobytes_per_agent_round",
                                                       "signatures_checked_per_agent_round", "gossip_objects_received_per_agent")},
        "network.objects_held_mean": rep["network"]["objects_held"]["mean"],
        "mean_true_quality_bought": rv["mean_true_quality_bought"],
        "share_bought_with_test_results": rv["share_bought_with_test_results"],
        "refunded_need_purchases": rv["refunded_need_purchases"],
        "bought_via_reviewer_endorsement": rv["bought_via_reviewer_endorsement"],
        "agents_that_both_sold_and_bought": fp["agents_that_both_sold_and_bought"],
    }
    for g in ("x", "no_x"):
        for k in ("mean_relevance", "positive_rate", "scam_share", "need_fulfilment", "purchases_per_consumer",
                  "surplus_per_consumer"):
            out[f"{g}.{k}"] = rep["groups"].get(g, {}).get(k)
    for r in rv["reviewers"]:
        kind = "honest_reviewers" if r["honest"] else "shill"
        out[f"{kind}.referral_income"] = out.get(f"{kind}.referral_income", 0.0) + r["referral_income"]
        out[f"{kind}.sample_spend"] = out.get(f"{kind}.sample_spend", 0.0) + r["sample_spend"]
        out[f"{kind}.mean_weight"] = r["mean_weight_among_persons"] if kind == "shill" else max(
            out.get(f"{kind}.mean_weight", 0.0), r["mean_weight_among_persons"])
    makers = [b for b in rep["both_drives"] if b["role"] == "maker"]
    out["makers_margin_on_goods_sold"] = round(sum(b["gross_margin_on_goods_sold"] for b in makers), 2) if makers else None
    out["makers_revenue"] = round(sum(b["sold_revenue"] for b in makers), 2) if makers else None
    out["honest_reviewers.samples_resold_for"] = round(sum(r["samples_resold_for"] for r in rv["reviewers"] if r["honest"]), 2)
    out["spearman_learned"] = rep["preference_learning"]["spearman_learned"]
    spam = [m for m in rep["merchants"] if m["name"].startswith("brandz-outlet")]
    if spam:
        out["spammer_acceptance"], out["spammer_blocked_by"] = spam[0]["acceptance"], sum(m["blocked_by"] for m in spam)
    return out


def summarize(reports: list[dict]) -> dict:
    def ms(vals):
        vals = [v for v in vals if v is not None]
        if not vals:
            return None
        return {"mean": round(statistics.fmean(vals), 4), "sd": round(statistics.stdev(vals), 4) if len(vals) > 1 else 0.0}

    heads = [headline(r) for r in reports]
    out: dict = {"seeds": [r["config"]["seed"] for r in reports],
                 "switches": {k: reports[0]["config"][k] for k in ("seller_push", "news_only", "private_prices", "publish", "buyer_pull", "browse", "evidence", "compare_quotes",
                                                                   "suppliers", "data_vendors", "reviewers", "creators",
                                                                   "platform", "platform_bargain", "platform_commission_bps", "wash", "budgets",
                                                                   "x_fraction", "strict_fraction", "gossip")}}
    for k in sorted({k for h in heads for k in h}):
        out[k] = ms([h.get(k) for h in heads])
    out["money_conserved_all"] = all(r["totals"]["money_conserved"] for r in reports)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rounds", type=int, default=0, help="default: 21 rounds of 8 hours, a week (--classic: 12 of 4)")
    ap.add_argument("--weeks", type=int, default=0, help="so many weeks: persons are paid at the beginning of each")
    ap.add_argument("--lead-days", type=int, default=3, help="days until what is made to order is ready (0: at once, as in every run before v0.8)")
    ap.add_argument("--batch-days", type=float, default=None, help="days until a batch for the shelf is ready (default: as many; 0: at once, as before v0.8)")
    ap.add_argument("--one-off", type=float, default=0.1, metavar="SHARE", help="what a thing costs more to make alone than in a batch, as a share of what it usually sells for")
    ap.add_argument("--hurry", type=float, default=1 / 3, metavar="SHARE", help="share of the goods that persons need which have to be there within two days")
    ap.add_argument("--waiting", type=float, default=0.02, metavar="SHARE", help="what a day between asking for a thing and having it takes off its worth")
    ap.add_argument("--shows", type=int, default=3, metavar="N", help="of each category a maker to order has so many different things on offer: what is on its shelf, and if that is "
                                                                      "less, things that could be made")
    ap.add_argument("--shelf", choices=("pieces", "batches", "none", "full"), default="pieces", help="what a maker to order keeps on its shelf: batches of one line in different sizes and colours, "
                    "batches of one thing, nothing, or (full) as before v0.8 batches of whatever comes next")
    ap.add_argument("--shelf-least", type=int, default=3, metavar="N", help="... but so many different things of each category at the least")
    ap.add_argument("--mixed-costs", action="store_true", help="a piece of a batch in which all are different costs its maker as much as one that is made alone")
    ap.add_argument("--shelf-days", type=float, default=7.0, help="... and how long that is to last, at the rate at which things were taken from it lately")
    ap.add_argument("--as-before", choices=("all", "makers"), nargs="?", const="all", default="",
                    help="as before v0.8, in the economy as it is now: makers show nothing that they could make, and what is sold out stays on offer; and (all) buyers do not know what they "
                         "may still spend, broadcast a request once, and bargain over the same thing again")
    ap.add_argument("--trial", type=float, default=60.0, metavar="HOURS", help="what a person gets from a seller of whom they have never kept anything is paid out so long after "
                                                                               "it came, though it looks right: found out in that time, it goes back (0: at once, as before v0.8)")
    ap.add_argument("--banks", type=int, default=1, help="with an account at each for everybody, and an equal part of their money")
    ap.add_argument("--carriers", type=int, default=1)
    ap.add_argument("--down", action="append", default=[], metavar="NAME:FROM-TO", help="a service that is away from that hour to that: escrow-a:168-216, bank:168-216, swiftship:168-216")
    ap.add_argument("--no-failover", action="store_true", help="nobody goes to another escrow, bank or carrier when the first is away (as before v0.8)")
    ap.add_argument("--consumers", type=int, default=24)
    ap.add_argument("--agents", type=int, default=0,
                    help="size of the whole population: every role scaled in proportion (56 is the default economy)")
    ap.add_argument("--transport", choices=["http", "memory"], default="memory",
                    help="memory: the bytes of the protocol without the sockets, and reproducible; http: one server per agent")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--seeds", type=int, default=1, help="repeat with seeds seed, seed+1, ...")
    ap.add_argument("--no-scammers", action="store_true")
    ap.add_argument("--llm", type=float, nargs="?", const=1.0, default=0.0, metavar="SHARE",
                    help="share of persons whose agent has a model that reads (see agora/llm.py for which)")
    ap.add_argument("--llm-looks-on", action="store_true", help="with --llm: the model is asked, and the rules decide")
    ap.add_argument("--trajectories", default="", metavar="FILE",
                    help="with --llm: write what the models saw, decided and got for it, one JSON line per decision")
    ap.add_argument("--llm-decides", action="store_true", help="with --llm: the model takes the decisions, too, and makers have one as well")
    ap.add_argument("--words", action="store_true", help="an economy in which it matters what a request and an offer say (agora/sim/worded.py)")
    ap.add_argument("--exact-words", action="store_true", help="with --words: agents buy only what is called just what was asked for, and ask about what comes closest")
    ap.add_argument("--stand-in", type=float, nargs="*", metavar="P", help="with --words: agents have a stand-in for a model that reads. It takes a "
                    "wrong thing for the right one, overlooks the right one, asks about it with these probabilities (default: none of the three)")
    ap.add_argument("--to-order", type=float, nargs="?", const=1.0, default=None, metavar="SHARE",
                    help="with --words and readers: makers make what a request asks for if nothing they have is it. Of all there is to choose from in a line of products, "
                         "each maker has this share (default 1.0)")
    ap.add_argument("--at-a-guess-too", action="store_true", help="with --to-order: such a maker still makes a batch of whatever comes next when somebody asks for something "
                                                                 "it has not got (as all makers did before v0.6: one such batch in six is what was asked for)")
    ap.add_argument("--needs-keep-their-worth", action="store_true", help="with --words: what somebody asked for is worth to them, when it comes, what it was worth when they asked, "
                                                                         "whatever they have bought of that category since (another way of counting, for comparison)")
    ap.add_argument("--say-why", type=float, default=1.0, metavar="SHARE", help="share of persons who say, when they send something back, whether it was not as described or not "
                                                                                "what they wanted after all (default 1; 0: nobody says so, and every return counts against its seller, as before v0.7)")
    ap.add_argument("--no-producer-learning", action="store_true", help="comparison: producers ignore feedback")
    ap.add_argument("--old-doors", action="store_true", help="comparison: sellers come with what everybody can have, and with nothing else (as before v0.5)")
    ap.add_argument("--no-private-prices", action="store_true", help="comparison: no price for one agent alone; everybody is told the same")
    ap.add_argument("--no-seller-push", action="store_true", help="comparison: nobody approaches anybody")
    ap.add_argument("--no-publishing", action="store_true", help="comparison: what is on offer is shown to who asks, and not passed on")
    ap.add_argument("--no-buyer-pull", action="store_true", help="comparison: nobody goes looking")
    ap.add_argument("--gossip", type=int, default=6, metavar="N", help="how often in 8 hours every agent compares notes with two others")
    ap.add_argument("--no-browse", action="store_true", help="comparison: buyers look only for what was asked for")
    ap.add_argument("--no-evidence", action="store_true", help="comparison: buyers ignore test reports")
    ap.add_argument("--no-compare", action="store_true", help="comparison: one seller per need")
    ap.add_argument("--platform", action="store_true", help="baseline: a central platform between persons and sellers")
    ap.add_argument("--platform-bargain", action="store_true", help="... on which agents compare and bargain as in the network")
    ap.add_argument("--platform-commission", type=float, default=15.0, metavar="PERCENT", help="... and what it takes of a sale")
    ap.add_argument("--classic", action="store_true", help="the v0.3 economy: full shelves, no budgets, every fake recognized")
    ap.add_argument("--wash", type=int, default=0, help="customers the counterfeit seller invents for itself")
    ap.add_argument("--social", type=float, default=None, help="share of persons open to meeting people (default 0.6)")
    ap.add_argument("--x-share", type=float, default=0.5, help="share of persons whose agent has X's ranking skills (on a platform: all)")
    ap.add_argument("--strict-share", type=float, default=0.6, help="share of persons who go by the strict labeler (on a platform: all)")
    ap.add_argument("--v02-economy", action="store_true",
                    help="the v0.2 population: no suppliers, data vendors, reviewers or creators")
    ap.add_argument("--out", default="runs/latest")
    args = ap.parse_args()
    if (args.platform_bargain or args.platform_commission != 15.0) and not args.platform:
        ap.error("--platform-bargain and --platform-commission are about the --platform baseline")
    if (args.trajectories or args.llm_looks_on or args.llm_decides) and not args.llm:
        ap.error("--trajectories, --llm-looks-on and --llm-decides are about models: they need --llm")
    if (args.exact_words or args.stand_in is not None or args.to_order is not None or args.needs_keep_their_worth) and not args.words:
        ap.error("--exact-words, --stand-in, --to-order and --needs-keep-their-worth are about what the words say: they need --words")
    if args.at_a_guess_too and args.to_order is None:
        ap.error("--at-a-guess-too is about makers that make to order: it needs --to-order")
    if args.llm and not a_model_answers(ap):
        return 2
    reports = []
    for i in range(args.seeds):
        kw = dict(transport=args.transport, seed=args.seed + i, platform=args.platform, wash=args.wash,
                  platform_bargain=args.platform_bargain, platform_commission_bps=round(100 * args.platform_commission),
                  scammers=not args.no_scammers, llm=args.llm, llm_looks_on=args.llm_looks_on, llm_decides=args.llm_decides, words=args.words, exact_words=args.exact_words,
                  stand_in=None if args.stand_in is None else dict(zip(("takes_wrong", "overlooks", "asks"), args.stand_in)), trajectories=args.trajectories,
                  to_order=args.to_order, on_the_spot=args.at_a_guess_too, needs_are_needs=args.needs_keep_their_worth, say_why=args.say_why,
                  trial=args.trial, lead_days=args.lead_days, batch_days=args.batch_days, one_off=args.one_off, hurry=args.hurry, waiting=args.waiting,
                  shelf=args.shelf, shelf_days=args.shelf_days, shelf_least=args.shelf_least, mixed_is_a_batch=not args.mixed_costs, shows=args.shows, as_before=args.as_before, banks=args.banks, carriers=args.carriers, failover=not args.no_failover,
                  down=tuple((name, *map(float, when.split("-"))) for name, when in (x.rsplit(":", 1) for x in args.down)),
                  producer_learning=not args.no_producer_learning, seller_push=not args.no_seller_push, news_only=not args.old_doors, private_prices=not args.no_private_prices, publish=not args.no_publishing,
                  buyer_pull=not args.no_buyer_pull, evidence=not args.no_evidence,
                  compare_quotes=not args.no_compare, browse=not args.no_browse, x_fraction=args.x_share,
                  strict_fraction=args.strict_share, gossip=args.gossip)
        cfg = SimConfig.scaled(args.agents, **kw) if args.agents else SimConfig(consumers=args.consumers, **kw)
        if args.classic:
            cfg = cfg.classic()
        if args.rounds:
            cfg.rounds = args.rounds
        if args.weeks:
            cfg.rounds = round(args.weeks * 168 / cfg.round_hours)
        if args.social is not None:
            cfg.social = args.social
        if args.v02_economy:
            cfg.suppliers = cfg.data_vendors = cfg.reviewers = cfg.creators = 0
            cfg.physical_producers = 6
        out = Path(args.out) / (f"seed{cfg.seed}" if args.seeds > 1 else "")
        reports.append(asyncio.run(run_world(cfg, out, verbose=args.seeds == 1)))
        if args.seeds > 1:
            h = headline(reports[-1])
            print(f"seed {cfg.seed}: deals {h['deals']} (first touch push {h['deals_first_seller_push']} / pull "
                  f"{h['deals_first_buyer_pull']}), needs met {h['need_fulfilment']}, GMV {h['gmv']}, "
                  f"quality bought {h['mean_true_quality_bought']}, bad-actor payouts {h['paid_out_to_bad_actors']}{unanswered(reports[-1])}",
                  flush=True)
    if args.seeds > 1:
        summary = summarize(reports)
        Path(args.out, "summary.json").write_text(json.dumps(summary, indent=2))
        print("\n== mean (sd) over seeds ==")
        for k, v in summary.items():
            if isinstance(v, dict) and "mean" in v:
                print(f"{k:>40}: {v['mean']} ({v['sd']})")
            elif k != "seeds":
                print(f"{k:>40}: {v}")
        return 0 if summary["money_conserved_all"] else 1
    rep = reports[0]
    fp = rep["first_principle"]
    print("\n== the first principle ==")
    print(f"{'deals by first touch':>28}: {fp['deals_by_first_touch']}")
    print(f"{'value by first touch':>28}: {fp['gmv_by_first_touch']}")
    print(f"{'seller initiative':>28}: {fp['seller_initiative']}")
    print(f"{'buyer initiative':>28}: {fp['buyer_initiative']}")
    print(f"{'persons needs':>28}: {fp['needs']}")
    print(f"{'both drives':>28}: {fp['agents_that_both_sold_and_bought']} of {fp['agents_with_both_drives']} agents both sold and bought")
    print("\n== goods and information ==")
    for kind in ("physical", "information"):
        for flow, d in sorted(rep["quadrants"][kind].items(), key=lambda kv: -kv[1]["amount"]):
            print(f"{kind:>12} {flow:<24} deals {d['deals']:>3}  units {d['units']:>5}  value {d['amount']}")
    if len(rep["weeks"]) > 1:
        print("\n== week by week ==")
        for x in rep["weeks"]:
            print(f"{'week ' + str(x['week']):>28}: needs met {x['met']} of {x['needs']} ({x['share_met']}), after {x['hours_until_met']} h; value created {x['value_created']}; "
                  f"goods made {x['units_made']}, sold {x['units_sold']}, on the shelf {x['units_unsold']} ({x['unsold_at_cost']} at cost); "
                  f"no money for it {x['no_money']}, the bank said no {x['bank_said_no']}, a service away {x['service_away']} (another way {x['went_another_way']})")
    print(f"\n{'supply chain':>28}: {rep['supply_chain']}")
    print(f"{'evidence':>28}: " + str({k: v for k, v in rep['reviewers'].items() if k != 'reviewers'}))
    for r in rep["reviewers"]["reviewers"]:
        print(f"{'reviewer ' + r['name']:>28}: {r}")
    print("\n== totals ==")
    for k, v in rep["totals"].items():
        print(f"{k:>28}: {v}")
    for g, d in rep["groups"].items():
        print(f"{GROUP_NAMES[g]:>28}: relevance {d['mean_relevance']}, liked {d['positive_rate']}, needs met "
              f"{d['need_fulfilment']}, purchases/person {d['purchases_per_consumer']}, surplus/person {d['surplus_per_consumer']}")
    print(f"{'preference learning':>28}: {rep['preference_learning']}")
    if "models" in rep:
        print("\n== models and rules, side by side ==")
        for k, v in rep["models"].items():
            for name, row in (v.items() if k in ("persons", "makers") else [("", v)]):
                print(f"{(k + ' ' + name).strip():>28}: {row}")
        print(unanswered(rep), end="")
    print(f"report written to {args.out}/report.md ({rep['wall_seconds']}s)")
    if not rep["totals"]["money_conserved"]:
        print("the money in the bank is not what it was at the start", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
