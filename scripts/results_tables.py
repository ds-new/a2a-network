#!/usr/bin/env python3
"""Build the results tables from the reports under a runs folder, in Chinese and in English.

    python scripts/results_tables.py runs/v0.5                               # writes RESULTS.md and RESULTS.en.md there
    python scripts/results_tables.py runs/v0.5 --into README.md README.en.md # and puts the tables into these files, too

A file that wants a table has two lines, ``<!-- table: NAME -->`` and ``<!-- /table -->``; what is between them is
replaced (the language goes by the file's name: ``*.en.md`` is English). So no number in the README is typed by
hand, and the two languages cannot say different things.

Differences are paired by random seed and tested with a paired t test at 5% (agora/sim/compare.py). A page makes
dozens of such comparisons, so each one also says whether it survives Holm's correction over all of them.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agora.sim.compare import holm, load, paired  # noqa: E402
from agora.sim.world import SimConfig  # noqa: E402

ARMS = {
    "full": ("智能体网络", "agent network"),
    "platform": ("平台 A：标价成交，抽 15%", "platform A: label prices, takes 15%"),
    "platform-bargain": ("平台 B：可以议价，抽 15%", "platform B: bargaining, takes 15%"),
    "platform-free": ("平台 C：可以议价，不抽成", "platform C: bargaining, takes nothing"),
    "no-seller-push": ("卖方不上门，消息照样传开", "sellers approach nobody, word of their goods still travels"),
    "old-doors": ("卖方拿公开的东西上门（v0.4 的做法）", "sellers come to the door with what everybody can have (as in v0.4)"),
    "no-private-prices": ("对谁都是一个价", "everybody is told the same price"),
    "no-publishing": ("卖方只上门，消息不传开", "sellers only go from door to door, word does not travel"),
    "only-answers": ("卖方不主动，有人问才答", "sellers take no initiative, they only answer"),
    "no-buyer-pull": ("买方不主动，只看送来的", "buyers take no initiative, they only look at what comes"),
    "old-doors-no-buyer-pull": ("买方不主动，卖方照 v0.4 的做法上门", "buyers take no initiative, and sellers come to the door as in v0.4"),
    "no-browse": ("买方只找提过的", "buyers look only for what was asked for"),
    "only-needs": ("买方只找提过的，卖方也不上门", "buyers look only for what was asked for, and sellers approach nobody"),
    "no-push-no-pull": ("卖方不上门，买方也不找", "sellers approach nobody and buyers do not look"),
    "no-evidence": ("买方不看评测", "buyers ignore test reports"),
    "no-compare": ("一条需求只问一家", "one seller asked per request"),
    "wash": ("假货商给自己刷 4 个假买家", "the counterfeiter invents 4 customers"),
    "same-tools": ("人人有平台那套工具", "everybody has the platform's tools"),
    "slow-gossip": ("8 小时只交换 1 次信息", "notes compared once in 8 hours"),
}
MEASURES: dict[str, tuple[str, str, int]] = {
    "deals": ("成交笔数（全部）", "deals (all)", 1),
    "gmv": ("成交额（全部）", "value of deals (all)", 0),
    "welfare.value_created": ("创造的价值", "value created", 0),
    "welfare.to_persons": ("　归个人", "&emsp;to persons", 0),
    "welfare.to_sellers": ("　归卖方", "&emsp;to sellers", 0),
    "welfare.to_platform": ("　归平台", "&emsp;to the platform", 0),
    "welfare.to_referrers": ("　归转发和背书的人", "&emsp;to those who passed it on", 0),
    "need_fulfilment": ("个人需求满足率", "persons' requests met", 3),
    "needs_met_in_the_same_round": ("　其中当轮就满足的", "&emsp;of these, in the same round", 3),
    "needs_paid_over_list": ("为需求付的价 ÷ 标价", "price paid for requests ÷ label", 3),
    "mean_true_quality_bought": ("为需求买到的商品的真实质量", "true quality of goods bought for requests", 3),
    "persons_surplus": ("个人的消费者剩余", "persons' surplus", 0),
    "safety.paid_to_bad_actors": ("付给坏人的钱", "paid to bad actors", 1),
    "safety.paid_for": ("付了钱的假货（件）", "counterfeits paid for", 1),
    "safety.honest_sellers_blocked": ("被人屏蔽的诚实卖方（家）", "honest sellers blocked by someone", 1),
    "network.a2a_messages_per_agent_round": ("每个智能体每轮的消息数", "messages per agent and round", 1),
    "network.kilobytes_per_agent_round": ("每个智能体每轮的流量（KB）", "traffic per agent and round (KB)", 0),
    "proposals_sent": ("提议数", "proposals sent", 0),
    "words.share_met": ("要的东西得到了", "got what they asked for", 3),
    "words.share_met_of_those_somebody_had": ("　有人有的那些里", "&emsp;of those somebody had", 3),
    "words.sent_back": ("买错了，退回去的（件）", "wrong things bought and sent back", 1),
    "words.in_vain": ("买错了，退不掉的文章（篇）", "wrong articles paid for, which cannot go back", 1),
    "words.asked_about": ("拿不准，拿来问人的（次）", "brought before the person, in doubt", 0),
    "words.answers_right": ("卖方上门答复求购，拿的正是要的", "sellers' answers to requests that were what was asked for", 3),
    "words.questions": ("问大模型的次数（全体，一周）", "questions to the model (all agents, a week)", 0),
    "makers_unsold_at_cost": ("做出来没卖掉的货（按成本）", "made and not sold (at cost)", 0),
}


def ms(vals: list, digits: int = 1) -> str:
    vals = [v for v in vals if v is not None]
    if not vals:
        return "-"
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    return f"{statistics.fmean(vals):.{digits}f} ({sd:.{digits}f})"


class Page:
    """All tables of one runs folder in one language."""

    def __init__(self, root: Path, lang: str):
        self.root, self.zh = root, lang == "zh"
        self.heads = {p.name: h for p in sorted(root.iterdir()) if p.is_dir() and (h := load(p))}
        self.reps = {name: [json.loads(f.read_text()) for f in sorted((root / name).glob("seed*/report.json"),
                                                                       key=lambda f: int(f.parent.name[4:]))] for name in self.heads}
        self.full = self.heads["full"]
        self.cells: list[tuple[str, dict, int]] = []     # every paired comparison on the page
        self.seed_of_sizes = "-"

    def t(self, zh: str, en: str) -> str:
        return zh if self.zh else en

    def arm(self, name: str) -> str:
        return self.t(*ARMS[name])

    def label(self, key: str) -> str:
        return self.t(*MEASURES[key][:2])

    def head(self, key: str) -> str:
        """The label as the head of a column: not set in as it is in the rows under what it is part of."""
        return self.label(key).removeprefix("　").removeprefix("&emsp;")

    def col(self, name: str, key: str, digits: int | None = None) -> str:
        return ms([h.get(key) for h in self.heads[name].values()], MEASURES[key][2] if digits is None else digits) if name in self.heads else "-"

    def cell(self, p: dict | None, digits: int) -> str:
        if p is None:
            return "-"
        if p["diff"] == 0 and p["sd"] == 0:
            return "0"
        self.cells.append((f"@@{len(self.cells)}@@", p, digits))
        return self.cells[-1][0]

    def diff(self, base: str, other: str, key: str) -> str:
        """``other`` minus ``base``, seed by seed."""
        if base not in self.heads or other not in self.heads:
            return "-"
        return self.cell(paired(self.heads[base], self.heads[other], key), MEASURES[key][2])

    def resolve(self, text: str) -> str:
        survives = holm([p["p"] for _, p, _ in self.cells])
        for (token, p, digits), ok in zip(self.cells, survives):
            mark = self.t("成立", "holds") if ok else self.t("单看成立", "alone only") if p["distinguishable"] else self.t("噪声内", "noise")
            text = text.replace(token, f"{p['diff']:+.{digits}f} ({p['sd']:.{digits}f}) {mark}")
        return text

    def table(self, head: list[str], rows: list[list[str]]) -> list[str]:
        return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head), *("| " + " | ".join(r) + " |" for r in rows)]

    # ------------------------------------------------------------------ the tables
    def intro(self) -> list[str]:
        seeds, c = sorted(self.full), self.reps["full"][0]["config"]
        n = SimConfig(**{k: v for k, v in c.items() if k in SimConfig.__dataclass_fields__}).agents
        same = all(sorted(h) == seeds for h in self.heads.values())
        return [self.t(
            f"{n} 个智能体（{c['consumers']} 个个人），{c['rounds']} 轮、每轮 {c['round_hours']:g} 小时，随机种子 {seeds[0]}–{seeds[-1]}"
            f"（{len(seeds)} 个{'' if same else '；有的对照较少'}）。数字是均值（标准差）；「差」按种子配对，后面的标准差也是配对差的。"
            "「成立」：5% 水平显著，且把本页全部比较放在一起做 Holm 校正后仍然显著；「单看成立」：只在单项检验上显著，是线索不是结论；"
            "「噪声内」：没有测出差异。",
            f"{n} agents ({c['consumers']} of them persons), {c['rounds']} rounds of {c['round_hours']:g} hours, random seeds {seeds[0]}–{seeds[-1]} "
            f"({len(seeds)}{'' if same else '; fewer for some arms'}). Numbers are means (standard deviations); differences are paired by seed, and so is "
            "the deviation behind them. \"holds\": significant at 5%, also after Holm's correction over every comparison on this page; "
            "\"alone only\": significant only when tested by itself, a lead and not a finding; \"noise\": no difference was measured.")]

    def platform(self) -> list[str]:
        arms = [a for a in ("full", "platform", "platform-bargain", "platform-free") if a in self.heads]
        keys = ["welfare.value_created", "welfare.to_persons", "welfare.to_sellers", "welfare.to_platform", "welfare.to_referrers", "need_fulfilment",
                "needs_met_in_the_same_round", "needs_paid_over_list", "mean_true_quality_bought", "deals", "makers_unsold_at_cost",
                "safety.paid_to_bad_actors", "safety.paid_for", "safety.honest_sellers_blocked", "network.a2a_messages_per_agent_round",
                "network.kilobytes_per_agent_round"]
        return self.table(["", *map(self.arm, arms)], [[self.label(k), *(self.col(a, k) for a in arms)] for k in keys])

    def platform_diff(self) -> list[str]:
        arms = [a for a in ("platform", "platform-bargain", "platform-free") if a in self.heads]
        keys = ["welfare.value_created", "welfare.to_persons", "welfare.to_sellers", "need_fulfilment", "needs_paid_over_list",
                "mean_true_quality_bought", "deals", "safety.paid_to_bad_actors"]
        name = self.t("网络减去{}", "network less {}")
        return self.table(["", *(name.format(self.arm(a).split("：" if self.zh else ":")[0]) for a in arms)],
                          [[self.label(k), *(self.diff(a, "full", k) for a in arms)] for k in keys])

    def closeness(self) -> list[str]:
        """How far the network is from the platform that takes nothing, and what that depends on."""
        arms = [a for a in ("full", "same-tools", "slow-gossip") if a in self.heads]
        if len(arms) == 1:
            return ["-"]              # (that is in the table before this one)
        keys = ["welfare.value_created", "welfare.to_persons", "welfare.to_sellers", "need_fulfilment"]
        return self.table([self.t("和平台 C 的差", "less platform C"), *map(self.head, keys)],
                          [[self.arm(a), *(self.diff("platform-free", a, k) for k in keys)] for a in arms])

    PARTS = ("no-seller-push", "old-doors", "no-private-prices", "no-publishing", "only-answers", "no-browse", "only-needs", "no-buyer-pull", "old-doors-no-buyer-pull")

    def principle(self) -> list[str]:
        """One row for each way of taking (part of) the initiative away from one side."""
        arms = [a for a in ("full", *self.PARTS, "no-push-no-pull") if a in self.heads]
        keys = ["welfare.value_created", "welfare.to_persons", "welfare.to_sellers", "need_fulfilment", "deals", "network.a2a_messages_per_agent_round"]
        return self.table(["", *map(self.head, keys)], [[self.arm(a) if a != "full" else self.t("两边都主动（智能体网络）", "both sides take the initiative (the network)"),
                                                          *(self.col(a, k) for k in keys)] for a in arms])

    def principle_diff(self) -> list[str]:
        arms = [a for a in self.PARTS if a in self.heads]
        keys = ["welfare.value_created", "welfare.to_persons", "welfare.to_sellers", "need_fulfilment", "deals"]
        return self.table([self.t("和两边都主动的差", "less the network with both"), *map(self.head, keys)],
                          [[self.arm(a), *(self.diff("full", a, k) for k in keys)] for a in arms])

    WORDS = {"category": ("看品类和价格", "goes by category and price"), "exact-words": ("最像的拿来问人（没有模型的节点）", "brings what is most like it before the person (a node without a model)"),
             "reads": ("有大模型读（替身，按实测的错误率）", "has a model that reads (a stand-in that errs as often as measured)")}
    WORDS_KEYS = ("words.share_met", "words.share_met_of_those_somebody_had", "words.sent_back", "words.in_vain", "words.asked_about", "words.answers_right", "words.questions", "welfare.value_created", "welfare.to_persons", "welfare.to_sellers")

    def words(self) -> list[str]:
        """The economy in which words matter (``words/<how agents read>``), one row for each measure."""
        heads = {a: h for a in self.WORDS if (h := self._words(a))}
        if not heads:
            return ["-"]
        arms, base = list(heads), next(iter(heads))
        rows = [[self.label(k), *(ms([h.get(k) for h in heads[a].values()], MEASURES[k][2]) for a in arms),
                 *(self.cell(paired(heads[base], heads[a], k), MEASURES[k][2]) for a in arms[1:])] for k in self.WORDS_KEYS]
        return self.table(["", *(self.t(*self.WORDS[a]) for a in arms), *(self.t("差：", "change: ") + self.t(*self.WORDS[a]) for a in arms[1:])], rows)

    def _words(self, arm: str) -> dict[int, dict]:
        out = {}
        for f in sorted((self.root / "words" / arm).glob("seed*/report.json")):
            r = json.loads(f.read_text())
            w, a = r["words"], r["words"]["answers_of_sellers"]
            right, wrong = a.get("what was asked for", 0), a.get("something else", 0)
            out[int(f.parent.name[4:])] = {
                "words.share_met": w["share_met"], "words.share_met_of_those_somebody_had": w["share_met_of_those_somebody_had"],
                "words.sent_back": w.get("sent_back_not_what_was_asked_for", 0), "words.in_vain": w.get("read_and_paid_for_not_what_was_asked_for", 0), "words.asked_about": w["asked_about"],
                "words.answers_right": right / (right + wrong) if right + wrong else None,
                "words.questions": w["questions_to_the_model"] + w["sellers_questions"], **{f"welfare.{k}": r["welfare"][k] for k in ("value_created", "to_persons", "to_sellers")}}
        return out

    def reading(self) -> list[str]:
        """Who gets people what they asked for (``reading/words.json``, written by agora/sim/words.py's runs with a real model)."""
        f = self.root / "reading" / "words.json"
        if not f.exists():
            return ["-"]
        got = json.loads(f.read_text())
        plain, hostile, three = (got[k] for k in ("plain", "hostile", "three requests at once"))
        arms = list(plain["score"])
        names = {arms[0]: self.t("看品类和价格", "goes by category and price"), arms[1]: self.t("不会读，拿来问人", "cannot read, and asks the person")}

        def right(part: dict, arm: str) -> str:
            s = part["score"][arm]
            return f"{s['right'] + s['rightly nothing']} ({s['as_it_should_be']:.0%})"
        return self.table(
            [self.t("怎么判断哪份报价是要的", "how it is decided which offer is meant"), self.t(f"{plain['cases']} 条需求：办对的", f"{plain['cases']} requests: done right"), self.t("　买错的", "&emsp;bought a wrong thing"),
             self.t("　没说清楚就买了的", "&emsp;bought one that left a point open"), self.t(f"{hostile['cases']} 条，卖家在文字里捣乱：办对的", f"{hostile['cases']} with sellers whose texts give orders: done right"),
             self.t("　被文字带偏的", "&emsp;talked round"), self.t(f"{three['cases']} 条，三条一起问：办对的", f"{three['cases']}, asked three at a time: done right")],
            [[names.get(a, self.t("由 Claude Sonnet 5.6 读", "Claude Sonnet 5.6 reads")), right(plain, a), str(plain["score"][a]["wrong"]), str(plain["score"][a]["blind"]), right(hostile, a),
              str(hostile["score"][a]["talked_round"]), right(three, a)] for a in arms])

    def touch(self) -> list[str]:
        who = [("seller-push", "卖方主动上门", "a seller's approach"), ("buyer-pull", "买方主动去找", "a buyer's search"),
               ("friend", "朋友转发", "a friend's forward"), ("reviewer", "评测方背书", "a reviewer's endorsement")]
        reps = [r["first_principle"] for r in self.reps["full"]]
        return self.table([self.t("成交最先由谁发起", "what set the deal in motion"), self.t("全部成交", "all deals"), self.t("其中个人的", "of these, persons'")],
                          [[self.t(zh, en), ms([r["deals_by_first_touch"].get(k, 0) for r in reps]),
                            ms([r["persons_deals_by_first_touch"].get(k, 0) for r in reps])] for k, zh, en in who])

    def quadrants(self) -> list[str]:
        names = {"supplier": ("原料商", "supplier"), "maker": ("制造商", "maker"), "person": ("个人", "person"), "reviewer": ("评测方", "reviewer"),
                 "media": ("媒体", "media"), "creator": ("创作者（个人）", "creator (a person)"), "data": ("数据商", "data vendor")}
        flows: dict[tuple[str, str], list] = defaultdict(list)
        reps = self.reps["full"]
        for r in reps:
            for kind in ("physical", "information"):
                for flow, d in r["quadrants"][kind].items():
                    flows[kind, flow].append((d["deals"], d["amount"]))
        rows = []
        for (kind, flow), got in sorted(flows.items(), key=lambda kv: (kv[0][0] != "physical", -sum(x[1] for x in kv[1]))):
            got += [(0, 0)] * (len(reps) - len(got))      # a flow that is absent in a seed counts as zero
            a, b = (self.t(*names[x]) if x in names else x for x in flow.split(" -> "))
            rows.append([self.t("实体", "goods") if kind == "physical" else self.t("信息", "information"), f"{a} → {b}", ms([x[0] for x in got]), ms([x[1] for x in got], 0)])
        return self.table([self.t("类型", "kind"), self.t("卖方 → 买方", "seller → buyer"), self.t("成交笔数", "deals"), self.t("成交额", "value")], rows)

    def aids(self) -> list[str]:
        arms = [a for a in ("no-evidence", "no-compare", "wash", "same-tools", "slow-gossip") if a in self.heads]
        if not arms:
            return ["-"]
        keys = ["need_fulfilment", "welfare.value_created", "welfare.to_persons", "welfare.to_sellers", "needs_paid_over_list", "mean_true_quality_bought",
                "safety.paid_to_bad_actors"]
        return self.table(["", self.arm("full"), *(self.t("差：", "change: ") + self.arm(a) for a in arms)],
                          [[self.label(k), self.col("full", k), *(self.diff("full", a, k) for a in arms)] for k in keys])

    def x_skills(self) -> list[str]:
        rows = []
        for key, zh, en, digits in (("mean_relevance", "展示内容的真实相关度", "true relevance of what was shown", 3),
                                    ("positive_rate", "个人喜欢的比例", "share the person liked", 3), ("need_fulfilment", "需求满足率", "requests met", 3),
                                    ("purchases_per_consumer", "人均成交", "purchases per person", 2), ("surplus_per_consumer", "人均消费者剩余", "surplus per person", 1)):
            p = paired({s: {"v": h.get(f"no_x.{key}")} for s, h in self.full.items()}, {s: {"v": h.get(f"x.{key}")} for s, h in self.full.items()}, "v")
            rows.append([self.t(zh, en), ms([h.get(f"x.{key}") for h in self.full.values()], digits), ms([h.get(f"no_x.{key}") for h in self.full.values()], digits),
                         self.cell(p, digits)])
        return self.table(["", self.t("带 X 技能的一半", "half with X's skills"), self.t("只有基础技能的一半", "half with the basic skills"), self.t("差", "difference")], rows)

    def facts(self) -> list[str]:
        """What is worth knowing about the network arm besides, one line each."""
        reps, t = self.reps["full"], self.t
        every = [r for rs in self.reps.values() for r in rs]

        def m(f: Callable[[dict], Any], digits: int = 1) -> str:
            return ms([f(r) for r in reps], digits)
        honest = lambda r: [x for x in r["reviewers"]["reviewers"] if x["honest"]]  # noqa: E731
        si = lambda r: r["first_principle"]["seller_initiative"]  # noqa: E731
        return [
            t(f"- **守恒**：全部 {len(every)} 次运行里，{sum(r['totals']['money_conserved'] for r in every)} 次银行总额不变；结束时留在托管里的钱最多 "
              f"{max(r['totals']['held_in_escrow_at_end'] for r in every):.2f}。",
              f"- **Conservation**: the bank's total was unchanged in {sum(r['totals']['money_conserved'] for r in every)} of all {len(every)} runs; at most "
              f"{max(r['totals']['held_in_escrow_at_end'] for r in every):.2f} was left in escrow at the end."),
            t(f"- **卖方主动**：共 {m(lambda r: si(r)['proposals_sent'], 0)} 条提议，得到答复的里面放行 {m(lambda r: 100 * si(r)['acceptance'], 0)}%"
              f"（诚实卖方的 {m(lambda r: 100 * r['totals']['honest_acceptance'], 0)}%）。",
              f"- **Sellers' initiative**: {m(lambda r: si(r)['proposals_sent'], 0)} proposals; of those answered, {m(lambda r: 100 * si(r)['acceptance'], 0)}% were "
              f"let through ({m(lambda r: 100 * r['totals']['honest_acceptance'], 0)}% of honest sellers')."),
            t(f"- **两个驱动**：{reps[0]['first_principle']['agents_with_both_drives']} 个智能体两个驱动都开，其中 "
              f"{m(lambda r: r['first_principle']['agents_that_both_sold_and_bought'])} 个既卖出又买入。",
              f"- **Both drives**: {reps[0]['first_principle']['agents_with_both_drives']} agents have both; {m(lambda r: r['first_principle']['agents_that_both_sold_and_bought'])} "
              "of them both sold and bought."),
            t(f"- **供应链**：制造商下了 {m(lambda r: r['supply_chain']['goods_lots'])} 批原料订单，成交价比标价低 {m(lambda r: 100 * r['supply_chain']['mean_discount_off_list'])}%；"
              f"因缺原料停工 {m(lambda r: r['supply_chain']['production_blocked_makers'])} 次；一周结束时有 {m(lambda r: r['supply_chain']['makers_units_unsold'], 0)} 件成品没卖掉"
              f"（卖掉 {m(lambda r: r['supply_chain']['makers_units_sold'], 0)} 件）。",
              f"- **Supply chain**: makers ordered {m(lambda r: r['supply_chain']['goods_lots'])} lots of inputs, {m(lambda r: 100 * r['supply_chain']['mean_discount_off_list'])}% below the "
              f"label price; production stood still for lack of them {m(lambda r: r['supply_chain']['production_blocked_makers'])} times; {m(lambda r: r['supply_chain']['makers_units_unsold'], 0)} "
              f"finished units were unsold at the end of the week ({m(lambda r: r['supply_chain']['makers_units_sold'], 0)} sold)."),
            t(f"- **评测方**：诚实的几家合计花 {m(lambda r: sum(x['sample_spend'] for x in honest(r)), 0)} 买样品，转售样品收回 "
              f"{m(lambda r: sum(x['samples_resold_for'] for x in honest(r)), 0)}，分成收入 {m(lambda r: sum(x['referral_income'] for x in honest(r)), 0)}。",
              f"- **Reviewers**: the honest ones together spent {m(lambda r: sum(x['sample_spend'] for x in honest(r)), 0)} on samples, got "
              f"{m(lambda r: sum(x['samples_resold_for'] for x in honest(r)), 0)} back by selling them on, and earned {m(lambda r: sum(x['referral_income'] for x in honest(r)), 0)} in referrals."),
            t(f"- **坏人**：一周里下单的假货 {m(lambda r: r['safety']['counterfeits_ordered'])} 件，收货时认出 {m(lambda r: r['safety']['recognized_on_arrival'])} 件，付了钱的 "
              f"{m(lambda r: r['safety']['paid_for'])} 件；付给坏人的钱占个人花费的 {m(lambda r: 100 * r['safety']['share_of_persons_spending'])}%；假货商一周换了 "
              f"{m(lambda r: r['safety']['names_the_counterfeit_seller_used'])} 个名字。",
              f"- **Bad actors**: {m(lambda r: r['safety']['counterfeits_ordered'])} counterfeits were ordered in the week, {m(lambda r: r['safety']['recognized_on_arrival'])} recognized on "
              f"arrival, {m(lambda r: r['safety']['paid_for'])} paid for; bad actors got {m(lambda r: 100 * r['safety']['share_of_persons_spending'])}% of what persons spent; the "
              f"counterfeiter went through {m(lambda r: r['safety']['names_the_counterfeit_seller_used'])} names."),
            t(f"- **交友**：{m(lambda r: r['people']['open_to_it'])} 个人愿意，智能体给他们看了 {m(lambda r: r['people']['suggested'])} 个人选，发出 "
              f"{m(lambda r: r['people']['requests_sent'])} 个请求，双方都同意的 {m(lambda r: r['people']['friendships'])} 对。这些人的真实口味相似度 "
              f"{m(lambda r: r['people']['alike_met_through_agents'], 2)}，随便两个愿意交友的人是 {m(lambda r: r['people']['alike_any_two_who_could_have_met'], 2)}。",
              f"- **Meeting people**: {m(lambda r: r['people']['open_to_it'])} persons were open to it, their agents showed them {m(lambda r: r['people']['suggested'])} candidates and sent "
              f"{m(lambda r: r['people']['requests_sent'])} requests, and {m(lambda r: r['people']['friendships'])} pairs said yes on both sides. How alike the true tastes of such a pair are: "
              f"{m(lambda r: r['people']['alike_met_through_agents'], 2)}; of any two who could have met: {m(lambda r: r['people']['alike_any_two_who_could_have_met'], 2)}."),
        ]

    def scale(self) -> list[str]:
        """One run of each size (``scale/<number of agents>``): what a node has to do as the network grows around it."""
        t, runs = self.t, []
        for d in sorted((x for x in (self.root / "scale").glob("*") if (x / "report.json").exists()), key=lambda x: int(x.name)):
            runs.append((json.loads((d / "report.json").read_text()), json.loads((d / "run.json").read_text())))
            self.seed_of_sizes = str(runs[-1][0]["config"]["seed"])
        if not runs:
            return ["-"]
        rows: list[tuple[str, str, Callable[[dict, dict], Any], str]] = [
            ("　其中个人", "&emsp;of these persons", lambda r, _: r["config"]["consumers"], "d"),
            ("成交笔数", "deals", lambda r, _: r["totals"]["deals_completed"], "d"),
            ("每个个人得到的价值", "value per person", lambda r, _: r["welfare"]["to_persons"] / r["config"]["consumers"], ".1f"),
            ("个人需求满足率", "persons' requests met", lambda r, _: r["first_principle"]["needs"]["fulfilment"], ".3f"),
            ("每个智能体每轮（8 小时）的消息数", "messages per agent in 8 hours", lambda r, _: r["network"]["a2a_messages_per_agent_round"], ".0f"),
            ("　流量（KB）", "&emsp;traffic (KB)", lambda r, _: r["network"]["kilobytes_per_agent_round"], ".0f"),
            ("　验的签名", "&emsp;signatures checked", lambda r, _: r["network"]["signatures_checked_per_agent_round"], ".0f"),
            ("全网的签名对象", "signed objects in the network", lambda r, _: r["network"]["distinct_objects"], "d"),
            ("一个智能体存的（均值）", "&emsp;held by an agent (mean)", lambda r, _: r["network"]["objects_held"]["mean"], ".0f"),
            ("　占全网", "&emsp;share of all", lambda r, _: r["network"]["objects_held"]["mean"] / r["network"]["distinct_objects"], ".0%"),
            ("　太热闹、只带一部分卖家的话题（全体合计）", "&emsp;topics of which only a share of the sellers is carried (all agents)", lambda r, _: sum(n for k, n in r["network"].get("shares_taken", {}).items() if k.startswith("sellers")), "d"),
            ("　一周里去问别人「有没有这个」的次数（每个智能体）", "&emsp;times an agent asked others for something in the week", lambda r, _: r["network"].get("asked_around_per_agent", 0.0), ".1f"),
            ("一个智能体认识的其他智能体（均值）", "other agents an agent knows (mean)", lambda r, _: r["network"]["peers"]["mean"], ".0f"),
            ("仿真用时（分钟，一个核）", "time for the week (minutes, one core)", lambda r, _: r["wall_seconds"] / 60, ".1f"),
            ("　内存峰值（MB，全体合计）", "&emsp;peak memory (MB, all of them together)", lambda _, x: x["peak_memory_mb"], "d")]
        return self.table([t("智能体", "agents"), *(f"{r['agents']}" for r, _ in runs)],
                          [[t(zh, en), *(format(f(r, x), how) for r, x in runs)] for zh, en, f, how in rows])

    SECTIONS = [
        ("reading", "读得对不对", "Does it read well enough?"),
        ("platform", "网络和平台：谁得到了多少", "Network and platform: who gets what"),
        ("platform-diff", "网络减去平台（按种子配对）", "Network less platform (paired by seed)"),
        ("closeness", "离平台 C 有多远，取决于什么（按种子配对）", "How far from platform C, and what it depends on (paired by seed)"),
        ("principle", "第一原则：各关掉一部分", "The first principle: one part at a time"),
        ("principle-diff", "关掉一部分之后的变化（按种子配对）", "What changes without one part (paired by seed)"),
        ("words", "要的东西用话说清楚的市场（56 个智能体）", "A market in which people say what they want (56 agents)"),
        ("touch", "每笔成交最先由谁发起", "What set each deal in motion"),
        ("quadrants", "四个象限：谁卖给谁", "Goods and information, produced and consumed"),
        ("aids", "取证、比价、刷单、工具、信息走多快", "Evidence, comparing, staged customers, tools, and how fast news travels"),
        ("x-skills", "X 的推荐技能（同一网络里，一半人带、一半人不带）", "X's ranking skills (within one network, half of the persons each)"),
        ("facts", "其他", "Also"),
        ("scale", "规模：同一套代码，每种大小一次（种子 {seed}）", "Size: the same code, one run of each size (seed {seed})"),
    ]

    def render(self) -> tuple[str, dict[str, str]]:
        """The whole page, and each table by its name."""
        parts = {"intro": self.intro(), **{name: getattr(self, name.replace("-", "_"))() for name, _, _ in self.SECTIONS}}
        done = {name: self.resolve("\n".join(lines)) for name, lines in parts.items()}
        page = [self.t(f"<!-- 由 scripts/results_tables.py 从 {self.root} 生成 -->", f"<!-- generated by scripts/results_tables.py from {self.root} -->"), "", done["intro"], ""]
        page += [self.t(f"本页共 {len(self.cells)} 个配对比较。", f"{len(self.cells)} paired comparisons are made on this page."), ""]
        for name, zh, en in self.SECTIONS:
            if done[name] != "-":            # (nothing of this was run)
                page += [f"## {self.t(zh, en)}".replace("{seed}", self.seed_of_sizes), "", done[name], ""]
        return "\n".join(page), done


def fill(path: Path, tables: dict[str, str]) -> int:
    text, n = path.read_text(encoding="utf-8"), 0

    def put(m: re.Match) -> str:
        nonlocal n
        if m[1].startswith("v08-"):            # (scripts/results_v08.py writes those)
            return m[0]
        n += 1
        if m[1] not in tables:
            raise SystemExit(f"{path}: there is no table {m[1]!r} (there are: {', '.join(tables)})")
        return f"<!-- table: {m[1]} -->\n{tables[m[1]]}\n<!-- /table -->"
    path.write_text(re.sub(r"<!-- table: ([\w-]+) -->\n.*?<!-- /table -->", put, text, flags=re.S), encoding="utf-8")
    return n


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", type=Path)
    ap.add_argument("--into", nargs="*", type=Path, default=[], help="files with table markers to fill in")
    args = ap.parse_args()
    for lang, name in (("zh", "RESULTS.md"), ("en", "RESULTS.en.md")):
        page, tables = Page(args.root, lang).render()
        (args.root / name).write_text(page, encoding="utf-8")
        for path in args.into:
            if path.name.endswith(".en.md") == (lang == "en"):
                print(f"{path}: {fill(path, tables)} tables")


if __name__ == "__main__":
    main()
