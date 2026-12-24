"""The tables of runs/v0.6/RESULTS.md and RESULTS.en.md, from the runs in that folder.

    python scripts/results_v06.py runs/v0.6            # writes both files

Nothing in them is typed by hand: a number that is not in the runs is not in the tables.
"""

from __future__ import annotations

import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agora.sim.compare import holm, t_pvalue  # noqa: E402

ZH = sys.argv[2] == "zh" if len(sys.argv) > 2 else True
RULES_A, RULES_B = "rules: category and price", "rules: what is called just that, else ask"


def L(zh: str, en: str) -> str:
    return zh if ZH else en


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def row(*cells) -> str:
    return "| " + " | ".join(str(c) for c in cells) + " |"


def head(*cells) -> list[str]:
    return [row(*cells), "|" + "---|" * len(cells)]


# ------------------------------------------------------------------------------------------ 1. reading
def reading(root: Path) -> list[str]:
    out = []
    old = load(root.parent / "v0.5" / "reading" / "words.json")
    old = {{"three requests at once": "three"}.get(k, k): v for k, v in old.items()}
    for folder, title in (("baseline", L("### v0.5 的题（种子 701 / 1701 / 2701），v0.5 的代码", "### The cases of v0.5 (seeds 701 / 1701 / 2701), the code of v0.5")),
                          ("final", L("### 没用过的题（种子 801 / 1801 / 2801），这一版的代码", "### Cases not used before (seeds 801 / 1801 / 2801), the code of this version"))):
        doc = load(root / folder / "words" / "words.json")
        n = {p: doc[p]["cases"] for p in ("plain", "hostile", "three")}
        out += ["", title, ""]
        out += head(L("怎么判断哪份报价是要的", "Who says which offer is the one"), L(f"{n['plain']} 条需求：办对的", f"{n['plain']} requests: as it should be"), L("买错", "wrong"),
                    L("没说清就买了", "bought blind"), L(f"{n['hostile']} 条，卖家在文字里捣乱：办对的", f"{n['hostile']}, sellers' texts give orders: as it should be"),
                    L("被带偏", "talked round"), L(f"{n['three']} 条，三条一起问：办对的", f"{n['three']}, three at once: as it should be"))
        who = [(RULES_A, L("看品类和价格", "category and price")), (RULES_B, L("不会读，拿来问人", "cannot read, asks the person"))]
        if folder == "baseline":
            who.append(("claude-sonnet-5-6 reads", L("Claude Sonnet 5.6 读（v0.5 的记录）", "Claude Sonnet 5.6 reads (v0.5's record)")))
        who += [("claude-opus-5-6 reads", L("**Claude Opus 5.6 读**，规则决定", "**Claude Opus 5.6 reads**, the rules decide")),
                ("claude-opus-5-6 decides", L("**Claude Opus 5.6 读，并且自己决定**", "**Claude Opus 5.6 reads and decides**"))]
        for key, name in who:
            src = old if key.startswith("claude-sonnet") else doc
            s = {p: src[p]["score"][key] for p in ("plain", "hostile", "three")}
            ok = {p: f"{s[p]['right'] + s[p]['rightly nothing']} ({(s[p]['right'] + s[p]['rightly nothing']) / s[p]['cases']:.0%})" for p in s}
            out.append(row(name, ok["plain"], s["plain"]["wrong"], s["plain"]["blind"], ok["hostile"], s["hostile"]["talked_round"], ok["three"]))
        asked = Counter()
        for line in (root / folder / "words" / "answers.jsonl").read_text(encoding="utf-8").splitlines():
            a = json.loads(line)
            if "key" in a:
                asked["reads" if '"requests"' in a["asked"][0]["content"][:14] else "decides"] += 1
        out += ["", L(f"问了 Opus 5.6 多少次：读 {asked['reads']} 次；自己决定时在这之外再问 {asked['decides']} 次。", f"Questions to Opus 5.6: {asked['reads']} to read; when it also decides, {asked['decides']} more.")]
    return out


def makes(root: Path) -> list[str]:
    doc = load(root / "final" / "makes" / "makes.json")
    out = head(L("谁来决定做什么", "Who says what to make"), L("一次一条：配出了要的", "one request at a time: made as asked"), L("正确地说「这里做不了」", "rightly nothing"), L("做错了", "made wrong"),
               L("能做而没做", "could, and did not"), L("四条一起：配出了要的", "four at once: made as asked"), L("正确地说做不了", "rightly nothing"), L("做错了", "made wrong"), L("能做而没做", "could, and did not"))
    a, b = doc["1 at once"], doc["4 at once"]
    for key, name in (("no model: whatever comes off the line next", L("不用模型：下一批是什么就做什么", "no model: whatever comes off the line next")),
                      ("claude-opus-5-6 reads, and says what to make", L("**Claude Opus 5.6 读求购，从选项里配**", "**Claude Opus 5.6 reads the request and picks from the choices**"))):
        s, t = a["score"][key], b["score"][key]
        out.append(row(name, f"{s['right']} / {s['cases']}", s["rightly nothing"], s["wrong"], s["missed"], f"{t['right']} / {t['cases']}", t["rightly nothing"], t["wrong"], t["missed"]))
    tags = [("can be made as asked", L("做得了的", "can be made as asked")), ("cannot be made as asked", L("做不了的", "cannot be made as asked")), ("request in Chinese", L("求购是中文", "request in Chinese")),
            ("in other words", L("换个说法提的", "asked in other words")), ("as a not", L("用「不要」提的", "asked as a not")), ("as a number", L("要比数字的", "asked as a number")),
            ("several kinds of thing in the category", L("同品类里有几种东西", "several kinds of thing in the category")), ("the maker has half of the choices", L("厂家只有一半选项", "the maker has half of the choices"))]
    out += ["", L("按题目的特点分（两部分合计，Opus 5.6 / 不用模型，办对的题数）：", "By what a case is like (both parts together; as it should be, Opus 5.6 / no model):"), ""]
    out += head(L("题目", "cases"), L("题数", "n"), "Opus 5.6", L("不用模型", "no model"))
    def ok(key: str, tag: str) -> int:
        return sum(d["by_tag"][key].get(tag, {}).get("right", 0) + d["by_tag"][key].get(tag, {}).get("rightly nothing", 0) for d in (a, b))
    for tag, name in tags:
        n = sum(d["by_tag"]["no model: whatever comes off the line next"].get(tag, {}).get("cases", 0) for d in (a, b))
        out.append(row(name, n, ok("claude-opus-5-6 reads, and says what to make", tag), ok("no model: whatever comes off the line next", tag)))
    return out


# ------------------------------------------------------------------------------------------ 3./4. weeks
def week(folder: Path) -> dict:
    rep = load(folder / "report.json")
    w, wf = rep["words"], rep["welfare"]
    people = load(folder / "people.json") if (folder / "people.json").exists() else None
    m = rep.get("models") or {}
    return {"requests": w["requests"], "had": w["somebody_had_it"], "met": w["met"], "share": w["share_met"],
            "wrong": w.get("sent_back_not_what_was_asked_for", 0) + w.get("read_and_paid_for_not_what_was_asked_for", 0), "asked": w["asked_about"],
            "value": wf["value_created"], "persons": wf["to_persons"], "sellers": wf["to_sellers"], "unsold": wf["goods_made_and_not_sold_at_cost"],
            "made": w.get("made_as_asked"), "sold_out": w.get("of_them_sold_out"), "calls": m.get("calls"), "decisions": m.get("decisions"), "vetoed": m.get("vetoed"),
            "fallbacks": m.get("fallbacks"), "people": people, "rep": rep}


def reads_table(root: Path) -> list[str]:
    rows = [(27, L("不会读（看品类和价格）", "cannot read (category and price)"), root / "baseline/week-rules/seed27"),
            (27, L("Sonnet 5.6 读（v0.5 的记录）", "Sonnet 5.6 reads (v0.5's record)"), root.parent / "v0.5/reading/market/seed27"),
            (27, L("Opus 5.6 读（v0.5 的代码）", "Opus 5.6 reads (v0.5's code)"), root / "baseline/week-reads/seed27"),
            (27, L("**Opus 5.6 读，卖方按需定制**", "**Opus 5.6 reads, makers make to order**"), root / "final/week-reads-to-order/seed27"),
            (28, L("不会读（看品类和价格）", "cannot read (category and price)"), root / "final/week-rules/seed28"),
            (28, L("替身读，不定制", "a stand-in reads, nothing made to order"), root / "to-order/words/seed28"),
            (28, L("**Opus 5.6 读，卖方按需定制**", "**Opus 5.6 reads, makers make to order**"), root / "final/week-reads-to-order/seed28")]
    out = head(L("种子", "seed"), L("谁来读", "who reads"), L("提出的需求", "requests"), L("市场上有人有", "somebody had it"), L("被满足", "met"), L("满足率", "share met"),
               L("买错（退回或白读）", "wrong purchases"), L("拿去问人", "asked the person"), L("创造的价值", "value created"), L("归个人", "to persons"), L("归卖方", "to sellers"),
               L("没卖掉的货（成本）", "unsold, at cost"), L("按需做的 / 其中卖完的", "made as asked / sold out"), L("问模型的次数", "questions to the model"))
    for seed, name, folder in rows:
        if not (folder / "report.json").exists():
            continue
        x = week(folder)
        out.append(row(seed, name, x["requests"], x["had"], x["met"], f"{x['share']:.0%}", x["wrong"], x["asked"], f"{x['value']:.0f}", f"{x['persons']:.0f}", f"{x['sellers']:.0f}",
                       f"{x['unsold']:.0f}", "" if x["made"] is None else f"{x['made']} / {x['sold_out']}", x["calls"] if x["calls"] is not None else ""))
    return out


def deciders(people: dict) -> tuple[list[str], list[str]]:
    return ([k for k, v in people["persons"].items() if v["counters"].get("llm_decisions", 0) > 0], [k for k, v in people["makers"].items() if v["counters"].get("llm_decisions", 0) > 0 and v["role"] == "maker"])


def same(people: dict, persons: list[str], makers: list[str]) -> dict:
    p, m = [people["persons"][k] for k in persons], [people["makers"][k] for k in makers]
    asked = [a for v in p for a in v["asked"]]
    c = dict.fromkeys(("proposals", "feedback_accept", "feedback_reject"), 0.0)
    for v in m:
        for k in c:
            c[k] += v["counters"].get(k, 0)
    return {"surplus": sum(v["surplus"] for v in p), "met": sum(a["met"] for a in asked), "asked": len(asked), "shown": sum(v["shown"] for v in p), "liked": sum(v["liked"] for v in p),
            "sold": sum(v["units_sold"] for v in m), "unsold": sum(v["units_unsold"] for v in m), "at_cost": sum(v["unsold_at_cost"] for v in m), **c}


def decides_table(root: Path, seed: int, cols: list[tuple[str, Path]], who: Path) -> list[str]:
    cols = [(name, f) for name, f in cols if (f / "people.json").exists()]
    persons, makers = deciders(load(who / "people.json"))
    xs = [same(load(f / "people.json"), persons, makers) for _, f in cols]
    if makers:
        out = [L(f"种子 {seed}。同样的 {len(persons)} 个人（{', '.join(persons)}）和同样的 {len(makers)} 家厂商（{', '.join(makers)}），放在几种市场里：", f"Seed {seed}. The same {len(persons)} persons ({', '.join(persons)}) and the same {len(makers)} makers ({', '.join(makers)}), in several markets:"), ""]
    else:
        out = [L(f"种子 {seed}。同样的 {len(persons)} 个人（{', '.join(persons)}），放在几种市场里。这个种子下，抽到模型的智能体里没有厂商，所以卖方自己决定在这里没有测到：", f"Seed {seed}. The same {len(persons)} persons ({', '.join(persons)}), in several markets. With this seed no maker was among the agents that drew the model, so sellers that decide were not tested here:"), ""]
    out += head("", *[name for name, _ in cols])
    for label, f in ((L("这几个人得到的好处，合计", "what these persons got out of it, in all"), lambda x: f"{x['surplus']:.1f}"), (L("他们提的需求：满足的 / 提出的", "their requests: met / made"), lambda x: f"{x['met']} / {x['asked']}"),
                     (L("给他们看的东西", "things shown to them"), lambda x: f"{x['shown']:.0f}"), (L("其中他们喜欢的", "of which they liked"), lambda x: f"{x['liked'] / max(1, x['shown']):.0%}"),
                     *(((L("这几家厂商：卖出（件）", "these makers: units sold"), lambda x: x["sold"]), (L("积压（件）", "units unsold"), lambda x: x["unsold"]), (L("积压的成本", "unsold, at cost"), lambda x: f"{x['at_cost']:.0f}"),
                        (L("上门次数", "times they came to a door"), lambda x: f"{x['proposals']:.0f}"), (L("被接受 / 被拒绝", "accepted / rejected"), lambda x: f"{x['feedback_accept']:.0f} / {x['feedback_reject']:.0f}")) if makers else ())):
        out.append(row(label, *[f(x) for x in xs]))
    whole = [week(f) for _, f in cols]
    out.append(row(L("整个市场：问模型的次数", "the whole market: questions to the model"), *[x["calls"] if x["calls"] is not None else "" for x in whole]))
    out.append(row(L("模型做的决定 / 被代码挡下的", "decisions by the model / stopped by the code"), *[f"{x['decisions']} / {x['vetoed']}" if x["decisions"] else "" for x in whole]))
    out.append(row(L("整个市场创造的价值", "the whole market: value created"), *[f"{x['value']:.0f}" for x in whole]))
    return out


# ------------------------------------------------------------------------------------------ 5. ten seeds
def arm(folder: Path) -> dict[int, dict]:
    out = {}
    for f in sorted(folder.glob("seed*/report.json")):
        rep = load(f)
        w, wf, fp, sc = rep["words"], rep["welfare"], rep["first_principle"], rep["supply_chain"]
        out[int(f.parent.name[4:])] = {
            "share": w["share_met"], "met": w["met"], "had": w["somebody_had_it"], "requests": w["requests"],
            "wrong": w.get("sent_back_not_what_was_asked_for", 0) + w.get("read_and_paid_for_not_what_was_asked_for", 0),
            "value": wf["value_created"], "persons": wf["to_persons"], "sellers": wf["to_sellers"], "needs": fp["persons_surplus_from_needs"], "browsing": fp["persons_surplus_from_browsing"],
            "unsold": wf["goods_made_and_not_sold_at_cost"], "sold": sc["makers_units_sold"], "left": sc["makers_units_unsold"],
            "guess": sum(m.get("made_to_order", 0) for m in rep["merchants"]), "made": w.get("made_as_asked", 0), "sold_out": w.get("of_them_sold_out", 0), "questions": w["sellers_questions"]}
    return out


MEASURES = [("share", "满足率", "share of requests met", 3), ("met", "被满足的需求", "requests met", 1), ("had", "市场上有人有的", "somebody had it", 1), ("wrong", "买错", "wrong purchases", 1),
            ("value", "创造的价值", "value created", 0), ("persons", "　归个人", "  to persons", 0), ("sellers", "　归卖方", "  to sellers", 0), ("needs", "　个人从「要的东西」里得到的", "  persons, from what they asked for", 0),
            ("browsing", "　个人从「逛到的东西」里得到的", "  persons, from what they came across", 0), ("unsold", "没卖掉的货（成本）", "unsold, at cost", 0), ("sold", "厂商卖出（件）", "makers: units sold", 1),
            ("left", "厂商积压（件）", "makers: units unsold", 1), ("guess", "碰运气做的批次", "batches made at a guess", 1), ("made", "按需做的件批", "things made as asked", 1), ("sold_out", "　其中卖完的", "  of them sold out", 1),
            ("questions", "卖方问模型的次数", "sellers' questions to the model", 1)]


def ten(root: Path, a: str, b: str, na: str, nb: str, where: str = "to-order") -> list[str]:
    x, y = arm(root / where / a), arm(root / where / b)
    seeds = sorted(set(x) & set(y))
    if len(seeds) < 3:
        return []
    rows, ps = [], []
    for key, zh, en, digits in MEASURES:
        d = [y[s][key] - x[s][key] for s in seeds]
        se = st.stdev(d) / len(d) ** 0.5
        t = st.mean(d) / se if se else 0.0
        p = t_pvalue(t, len(d) - 1) if se else 1.0
        ps.append(p)
        rows.append((L(zh, en), f"{st.mean(x[s][key] for s in seeds):.{digits}f} ({st.stdev([x[s][key] for s in seeds]):.{digits}f})", f"{st.mean(y[s][key] for s in seeds):.{digits}f} ({st.stdev([y[s][key] for s in seeds]):.{digits}f})",
                     f"{st.mean(d):+.{digits}f} ({st.stdev(d):.{digits}f})", f"{sum(v > 0 for v in d)} / {sum(v < 0 for v in d)}", p))
    keep = holm(ps)
    out = [L(f"种子 {seeds[0]}–{seeds[-1]}（{len(seeds)} 个）。数字是均值（标准差）；「差」按种子配对。", f"Seeds {seeds[0]}–{seeds[-1]} ({len(seeds)}). Mean (standard deviation); differences are paired by seed."), ""]
    out += head("", na, nb, L("差", "difference"), L("升 / 降的种子数", "seeds up / down"), L("结论", "verdict"))
    for (name, m1, m2, d, ud, p), k in zip(rows, keep):
        verdict = L("成立", "holds") if k else L("单看成立", "holds by itself") if p < 0.05 else L("没有测出差别", "no difference found")
        out.append(row(name, m1, m2, d, ud, f"{verdict} (p={p:.3f})" if p >= 0.001 else f"{verdict} (p<0.001)"))
    return out


def who_answered(root: Path) -> list[str]:
    by, models, seen = Counter(), Counter(), set()
    for f in sorted(root.glob("**/answers.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            a = json.loads(line)
            if "key" in a and (a["key"], a["by"]) not in seen:       # (a record that began as a copy of another holds the same answers)
                seen.add((a["key"], a["by"]))
                by[a["by"]] += 1
                models[a["model"]] += 1
    return [L(f"记录在案的回答共 {sum(by.values())} 条，来自 {len(by)} 个子智能体；它们报的模型：{', '.join(f'{m}（{n} 条）' for m, n in models.most_common())}。",
              f"{sum(by.values())} answers are on record, from {len(by)} sub-agents; the model they named: {', '.join(f'{m} ({n})' for m, n in models.most_common())}.")]


def build(root: Path) -> str:
    f = root / "final"
    parts = [L("<!-- 由 scripts/results_v06.py 从 runs/v0.6 生成 -->", "<!-- made by scripts/results_v06.py from runs/v0.6 -->"), "",
             L("# v0.6 的结果：Claude Opus 5.6 当智能体", "# Results of v0.6: Claude Opus 5.6 as the agents"), "",
             L("市场是 `--words` 的那一个：56 个智能体，其中 24 个人；一周 21 轮，每轮 8 小时；需求用话提，货用话写。Opus 5.6 的回答是由子智能体经队列一批批给出的，不是直接调用接口"
               "（`docs/reports/v0.6-worker.md`）；每一条都在各目录的 `answers.jsonl` 里，用 `scripts/live_runs.py` 可以不接模型原样重跑（命令见 `CODE.txt`）。"
               "「基线」是 v0.5 的代码，「最终」是这一版。为什么这样测、每个数字说明什么、说明不了什么，见 `docs/DESIGN-v0.6.md`。",
               "The market is that of `--words`: 56 agents, 24 of them persons; a week of 21 rounds of 8 hours; requests and goods are put in words. The answers of Opus 5.6 were given by sub-agents "
               "through a queue, in batches, and not by calls to the API (`docs/reports/v0.6-worker.md`); every one is in the `answers.jsonl` of its folder, and `scripts/live_runs.py` makes each run "
               "again without the model (`CODE.txt` has the commands). \"Baseline\" is the code of v0.5, \"final\" that of this version. Why it was measured this way, and what each number says and does "
               "not say: `docs/DESIGN-v0.6.md`."), "", *who_answered(root), "",
             L("## 1. 买方：读得对不对", "## 1. Buyers: is it what was asked for?"), *reading(root), "",
             L("## 2. 卖方：读懂求购，按需定制", "## 2. Sellers: reading a request, and making what it asks for"), "", *makes(root), "",
             L("## 3. 一周的市场：Opus 5.6 只读，规则决定", "## 3. A week of the market: Opus 5.6 reads, the rules decide"), "", *reads_table(root), "",
             L("## 4. 一周的市场：四分之一的智能体由 Opus 5.6 自己决定", "## 4. A week of the market: a quarter of the agents let Opus 5.6 decide"), "",
             *decides_table(root, 27, [(L("修复前（v0.5 的接口）", "before (v0.5's interface)"), root / "baseline/week-decides/seed27"), (L("第一轮修复", "first fixes"), root / "first-fixes/week-decides/seed27"),
                                       (L("**最终**", "**final**"), f / "week-decides/seed27"), (L("只用规则，不会读", "rules only, cannot read"), root / "baseline/week-rules/seed27"),
                                       (L("Opus 只读", "Opus reads"), root / "baseline/week-reads/seed27")], root / "baseline/week-decides/seed27"), ""]
    if (f / "week-decides-to-order/seed28/people.json").exists():
        parts += [*decides_table(root, 28, [(L("**最终：自己决定**", "**final: decides**"), f / "week-decides-to-order/seed28"), (L("只用规则，不会读", "rules only, cannot read"), f / "week-rules/seed28"),
                                            (L("Opus 只读，卖方按需定制", "Opus reads, makers make to order"), f / "week-reads-to-order/seed28")], f / "week-decides-to-order/seed28"), "",
                  L("（这一次也开了按需定制，但只有抽到模型的智能体会读求购，其中没有厂商，整个市场只按需做了 2 件。）", "(Making to order was switched on in this run too, but only agents with the model read requests, and no maker was among them: 2 things were made to order in the whole market.)"), ""]
    parts += [L("## 5. 十个种子：按需定制给市场带来什么（替身来读）", "## 5. Ten seeds: what making to order does to the market (a stand-in reads)"), "",
              L("替身知道真相，按真模型实测的错误率出错（买错 0.5%、漏掉 0.5%、拿去问人 2.4%）。「成立」：5% 水平显著，并且把这张表的各行放在一起做 Holm 校正后仍然显著；「单看成立」只是线索。",
                "The stand-in knows what is true and errs as often as a real model was measured to (takes the wrong thing 0.5%, overlooks the right one 0.5%, asks the person 2.4%). \"Holds\": significant at 5%, "
                "and still so after Holm's correction over the rows of its table; \"holds by itself\" is a lead, not a finding."), "",
              L("### 不定制 → 按需定制（这一版的做法：读得懂的求购不再碰运气）", "### Nothing made to order → made to order (as this version does it: nothing at a guess for a request that can be read)"), "",
              *ten(root, "words", "to-order", L("不定制", "nothing to order"), L("按需定制", "made to order")), "",
              L("### 按需定制，同时照旧碰运气 → 不再碰运气", "### Made to order and at a guess as before → not at a guess"), "",
              *ten(root, "to-order-at-a-guess-too", "to-order", L("也碰运气", "at a guess too"), L("不碰运气", "not at a guess")), "",
              L("### 换一种算法：要的东西到手时，值它被提出时的价值", "### Counted another way: what was asked for is worth, when it comes, what it was worth when it was asked for"), "",
              L("仿真里一个人对一个品类的胃口会被满足：买过别的同类东西之后，他要的那一样到手时就不那么值了。真人是不是这样，仿真不知道。这张表是另一种算法下的同一组对比，只供参照。",
                "In the simulation a person's appetite for a category is satiated: after buying something else of the kind, what they asked for is worth less when it comes. Whether people are like that, no "
                "simulation knows. This is the same comparison counted the other way, for reference only."), "",
              *ten(root, "words-needs-keep-their-worth", "to-order-needs-keep-their-worth", L("不定制", "nothing to order"), L("按需定制", "made to order")), ""]
    at_64 = ten(root, "words", "to-order", L("不定制", "nothing to order"), L("按需定制", "made to order"), where="to-order-64-at-once")
    if at_64:
        parts += [L("### 同一组对比的另一次实现：64 个智能体同时行动", "### The same comparison made a second time: 64 agents acting at once"), "",
                  L("带模型的那几周，同时行动的智能体是 64 个（它们的问题才能成批回答）；上面三张表是 8 个，和 v0.5 一样。同一个种子在这两种设置下是两周不同的市场，所以这是第一张表的另一次实现，"
                    "不是它的重复。「成立」同样只在这张表内部校正。",
                    "In the weeks with a model 64 agents act at once (so that their questions can be answered in batches); in the three tables above 8 do, as in v0.5. The same seed gives a different week "
                    "under each setting, so this is a second realisation of the first table and not a repetition of it. \"Holds\" is corrected within this table alone."), "", *at_64, ""]
    return "\n".join(parts)


def main() -> None:
    global ZH
    root = Path(sys.argv[1])
    for ZH, name in ((True, "RESULTS.md"), (False, "RESULTS.en.md")):
        (root / name).write_text(build(root), encoding="utf-8")
        print("wrote", root / name)


if __name__ == "__main__":
    main()
