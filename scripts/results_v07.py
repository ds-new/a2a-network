"""The tables of runs/v0.7/RESULTS.md and RESULTS.en.md, from the runs in that folder.

    python scripts/results_v07.py runs/v0.7 zh         # writes RESULTS.md
    python scripts/results_v07.py runs/v0.7 en         # writes RESULTS.en.md (one language a run)

Nothing in them is typed by hand: a number that is not in the runs is not in the tables. Every "difference" is paired by seed; the interval
is Student's t at 95%, and p comes from an exact permutation test over the signs of the paired differences (2^10 = 1024 ways for ten seeds).
"""

from __future__ import annotations

import itertools
import json
import math
import statistics as st
import sys
from pathlib import Path

ZH = sys.argv[2] == "zh" if len(sys.argv) > 2 else True
T95 = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571, 7: 2.447, 8: 2.365, 9: 2.306, 10: 2.262, 11: 2.228, 12: 2.201}


def L(zh: str, en: str) -> str:
    return zh if ZH else en


def row(*cells) -> str:
    return "| " + " | ".join(str(c) for c in cells) + " |"


def head(*cells) -> list[str]:
    return [row(*cells), "|" + "---|" * len(cells)]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def seeds_of(root: Path, arm: str) -> list[int]:
    return sorted(int(p.name.rsplit("-", 1)[1]) for p in (root / "arms").glob(f"{arm}-*") if p.is_dir())


def value(rep: dict, where: str | None, key: str):
    if where == "merchants":            # one number summed over the sellers
        return sum(m.get(key, 0) for m in rep.get("merchants", []))
    return (rep.get(where) or {}).get(key)


def paired(a: list[float], b: list[float]) -> tuple[float, float, float, float]:
    """(mean difference, the ends of the 95% interval, p). The two lists are the same seeds, in the same order."""
    d = [x - y for x, y in zip(a, b)]
    n = len(d)
    m = st.fmean(d)
    sd = st.stdev(d) if n > 1 else 0.0
    se = sd / math.sqrt(n) if sd else 0.0
    t = abs(m / se) if se else (0.0 if m == 0 else float("inf"))
    worse = 0
    for signs in itertools.product((1, -1), repeat=n):
        xs = [s * x for s, x in zip(signs, d)]
        mm = st.fmean(xs)
        ss = st.stdev(xs) if n > 1 else 0.0
        tt = abs(mm / (ss / math.sqrt(n))) if ss else (0.0 if mm == 0 else float("inf"))
        worse += tt >= t - 1e-12
    half = T95.get(n, 1.96) * se
    return m, m - half, m + half, worse / 2 ** n


KEYS = [
    ("share_met", "words", "share_met", L("需求满足率", "requests met"), 3),
    ("met", "words", "met", L("满足的需求（条）", "requests met (of)"), 1),
    ("requests", "words", "requests", L("提出的需求（条）", "requests made"), 1),
    ("wrong", "words", "sent_back_not_what_was_asked_for", L("买错了退回去（次）", "sent back: not what was asked for"), 1),
    ("read_wrong", "words", "read_and_paid_for_not_what_was_asked_for", L("买错的文章（篇）", "paid for, and not what was asked for"), 1),
    ("not_wanted", "merchants", "as_described_and_not_wanted", L("　其中说了「东西没问题，我不要了」", "  of them called as described and not wanted"), 1),
    ("honest_sent_back", "safety", "honest_goods_sent_back", L("好货被退回去（件）", "honest goods sent back"), 1),
    ("honest_labelled", "safety", "honest_sellers_labelled", L("被标注方警告的老实卖家", "honest sellers labelled"), 1),
    ("bad_labelled", "safety", "bad_sellers_labelled", L("被警告的骗子", "bad sellers labelled"), 1),
    ("counterfeits_paid", "safety", "paid_for", L("假货买下了（件）", "counterfeits paid for"), 1),
    ("made", "words", "made_as_asked", L("按需定制（件）", "made to order"), 1),
    ("bought", "words", "of_them_bought", L("　其中有人买的", "  of them bought"), 1),
    ("by_asker", "words", "of_them_bought_by_who_asked", L("　其中买它的就是提求购的人", "  of them bought by who asked"), 1),
    ("guess", "words", "made_whatever_came_next_honest", L("老实厂商碰运气做的批次", "honest makers' batches at a guess"), 1),
    ("value", "welfare", "value_created", L("创造的价值", "value created"), 1),
    ("persons", "welfare", "to_persons", L("　归个人", "  to persons"), 1),
    ("sellers", "welfare", "to_sellers", L("　归卖方", "  to sellers"), 1),
    ("unsold", "welfare", "goods_made_and_not_sold_at_cost", L("做出来没卖掉（成本）", "made and not sold, at cost"), 1),
    ("questions", "words", "questions_to_the_model", L("买方问模型的次数", "questions, buyers"), 1),
    ("sellers_questions", "words", "sellers_questions", L("卖方问模型的次数", "questions, sellers"), 1),
]


def table(root: Path, arm_a: str, arm_b: str, name_a: str, name_b: str, title: str) -> list[str]:
    seeds = [s for s in seeds_of(root, arm_a) if s in seeds_of(root, arm_b)]
    reps = {arm: {s: load(root / "arms" / f"{arm}-{s}" / "report.json") for s in seeds} for arm in (arm_a, arm_b)}
    seeds = [s for s in seeds if reps[arm_a][s] and reps[arm_b][s]]
    if len(seeds) < 2:
        return []
    out = ["", title, "", L(f"（{len(seeds)} 个种子：{', '.join(map(str, seeds))}）", f"({len(seeds)} seeds: {', '.join(map(str, seeds))})"), ""]
    out += head("", name_a, name_b, L("差", "difference"), "95%", "p")
    for _, where, key, label, places in KEYS:
        a = [value(reps[arm_a][s], where, key) for s in seeds]
        b = [value(reps[arm_b][s], where, key) for s in seeds]
        if all(x is None for x in a) and all(x is None for x in b):
            continue
        if all(x is None for x in a) or all(x is None for x in b):
            a = [0.0 if x is None else x for x in a]      # (what the other arm does not do at all: nothing made to order is nothing made)
            b = [0.0 if x is None else x for x in b]
        if any(x is None for x in a + b) or all(not x for x in a + b):
            continue
        m, lo, hi, p = paired([float(x) for x in a], [float(x) for x in b])
        f = f"{{:.{places}f}}"
        out.append(row(label, f.format(st.fmean(a)), f.format(st.fmean(b)), ("+" if m >= 0 else "") + f.format(m),
                       f"{('+' if lo >= 0 else '') + f.format(lo)} … {('+' if hi >= 0 else '') + f.format(hi)}", f"{p:.3f}"))
    return out


def week(root: Path, folder: str) -> dict | None:
    rep = load(root / folder / "report" / "report.json")
    people = load(root / folder / "people.json")
    return None if rep is None else {"report": rep, "people": people or {}}


def weeks(root: Path) -> list[str]:
    reads, decides = week(root, "week-reads"), week(root, "week-decides")
    if reads is None:
        return []
    out = ["", L("## 2. Opus 的一周（没见过的种子 41，四分之一的智能体有模型）",
                 "## 2. A week with Opus (seed 41, not used before; a quarter of the agents have the model)"), "",
           L("答题的十二个子智能体都把自己的模型号报为 `claude-opus-5`（v0.6 那一批报的是 `claude-opus-5-6`），每条回答旁边都记着报的是什么。",
             "Each of the twelve sub-agents that answered reported its own model as `claude-opus-5` (v0.6's reported `claude-opus-5-6`); "
             "every answer line carries what was reported."), ""]
    out += [L("这两周跑在把这两个数写下来之前（`needs_met_of`，这一版加的）。第十五次验收用自己的探针把两周都重放了一遍，量出来的是："
              "**只读 9/10，自己决定 8/11**（有模型的三个人），其余 21 人是 69/92 和 68/88。所以「0.9 → 0.727」是**少满足一条、多提出一条**："
              "按这两个数做 Fisher 精确检验，p = 0.59。",
              "These two weeks were run before the version that writes those two numbers down (`needs_met_of`, added here). The fifteenth verification "
              "replayed both weeks with a probe of its own and measured: **9/10 reading and 8/11 deciding** for the three persons with the model, and "
              "69/92 and 68/88 for the other 21. So \"0.9 to 0.727\" is **one need fewer met and one need more raised**: Fisher's exact test on those "
              "two gives p = 0.59."), ""]
    cols = [L("只读，规则决定", "reads, the rules decide")] + ([L("它自己决定", "it decides")] if decides else [])
    out += head("", *cols)
    arms = [reads] + ([decides] if decides else [])

    def persons(w: dict, key: str, who: str = "model") -> str:
        p = ((w["report"].get("models") or {}).get("persons") or {}).get(who) or {}
        return f"{p.get(key)}" if key in p else "-"

    def how_many(w: dict, who: str = "model") -> str:
        """Of how many. A ratio over three people says nothing without it (the fifteenth verification). Runs made before this version wrote the two
        numbers down do not have them; what they are for these two weeks is said under the table."""
        got = ((w["report"].get("models") or {}).get("persons") or {}).get(who) or {}
        of = got.get("needs_met_of")
        return f"{of[0]} / {of[1]}" if of else "-"
    rows = [(L("整个市场：提出的需求", "the whole market: requests made"), lambda w: w["report"]["words"]["requests"]),
            (L("整个市场：满足的", "the whole market: met"), lambda w: w["report"]["words"]["met"]),
            (L("整个市场：满足率", "the whole market: share met"), lambda w: w["report"]["words"]["share_met"]),
            (L("创造的价值", "value created"), lambda w: w["report"]["welfare"]["value_created"]),
            (L("归个人", "to persons"), lambda w: w["report"]["welfare"]["to_persons"]),
            (L("有模型的人：每人获益", "persons with the model: surplus each"), lambda w: persons(w, "surplus_per_person")),
            (L("有模型的人：需求满足率", "persons with the model: needs met"), lambda w: persons(w, "needs_met")),
            (L("　（满足的／提出的）", "  (met / raised)"), lambda w: how_many(w)),
            (L("其余的人：每人获益", "the others: surplus each"), lambda w: persons(w, "surplus_per_person", "rules")),
            (L("其余的人：需求满足率", "the others: needs met"), lambda w: persons(w, "needs_met", "rules")),
            (L("　（满足的／提出的）", "  (met / raised)"), lambda w: how_many(w, "rules")),
            (L("按需定制（件）／其中有人买的", "made to order / of them bought"),
             lambda w: f'{w["report"]["words"].get("made_as_asked", 0)} / {w["report"]["words"].get("of_them_bought", 0)}'),
            (L("问模型的次数", "questions to the model"), lambda w: (w["report"].get("models") or {}).get("calls")),
            (L("被代码挡下的决定", "decisions the code stopped"), lambda w: (w["report"].get("models") or {}).get("vetoed")),
            (L("做出来没卖掉（成本）", "made and not sold, at cost"), lambda w: w["report"]["welfare"]["goods_made_and_not_sold_at_cost"])]
    for label, get in rows:
        out.append(row(label, *(get(w) for w in arms)))
    return out


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "runs/v0.7")
    out = [L("# v0.7 的结果", "# v0.7: the numbers"), "",
           L("由 `python scripts/results_v07.py runs/v0.7` 从这个文件夹里的运行记录生成。每个「差」按种子配对，95% 是 Student t 区间，p 是对配对差的符号做的精确置换检验。",
             "Made by `python scripts/results_v07.py runs/v0.7` from the runs in this folder. Every difference is paired by seed; 95% is a Student t interval, and p comes from an exact permutation test over the signs of the paired differences."),
           "",
           L("两件事在读表之前要知道（第十五次验收指出的）：**区间和 p 来自两种检验**——区间是正态的近似，p 是精确的；少数几行里区间不含 0 而 p 却大于 0.05（计数这种离散的数上更容易这样），这时候以 p 为准。**十个种子的 p 最小只能是 0.002**（1024 种符号里算上原样和镜像那两种），所以「p = 0.002」读作「十个种子一边倒」，不是更精确的东西。",
             "Two things to know before reading the tables (the fifteenth verification): **the interval and the p come from two different tests** - the interval is the normal approximation, the p is exact. In a few rows the interval excludes zero while p is above 0.05 (counts, being discrete, do this more easily); there the p is the one to believe. **Over ten seeds the smallest p the test can give is 0.002** (the identity and its mirror are always counted among the 1024 sign patterns), so \"p = 0.002\" reads as \"all ten seeds went the same way\", not as anything finer."),
           "", L("## 1. 十个种子的对照（一周的市场，56 个智能体）", "## 1. Ten seeds (a week of the market, 56 agents)")]
    out += table(root, "order1", "order0", L("按需定制", "made to order"), L("不定制", "nothing to order"),
                 L("### 1.1 按需定制，每个厂商什么都能做（替身来读）", "### 1.1 Made to order, every maker can make everything (a stand-in reads)"))
    out += table(root, "half", "order0", L("一半选项", "half the choices"), L("不定制", "nothing to order"),
                 L("### 1.2 ……每家只有一半的选项", "### 1.2 ... each maker has half of the choices"))
    out += table(root, "order1", "half", L("全部选项", "every choice"), L("一半选项", "half"),
                 L("### 1.3 两者之差", "### 1.3 The difference between the two"))
    out += table(root, "blind1", "blind0", L("说原因", "says why"), L("不说", "says nothing"),
                 L("### 1.4 退货说原因，在一个谁都不会读的市场里", "### 1.4 Returns that say why, in a market where nobody reads"))
    out += table(root, "why1", "why0", L("说原因", "says why"), L("不说", "says nothing"),
                 L("### 1.5 ……在一个人人都会读的市场里（替身）", "### 1.5 ... in a market where everybody reads (a stand-in)"))
    out += table(root, "order1", "guess", L("按需定制", "made to order"), L("定制之外还碰运气", "and batches at a guess too"),
                 L("### 1.6 定制之外还让厂商碰运气做（第十五次验收：这一组一直在记录里，没进过表）",
                   "### 1.6 ... with makers also making batches at a guess (the fifteenth verification: recorded all along, in no table until now)"))
    out += weeks(root)
    name = "RESULTS.md" if ZH else "RESULTS.en.md"
    (root / name).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{root / name}: {len(out)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
