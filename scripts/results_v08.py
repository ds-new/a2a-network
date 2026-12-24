"""The tables of runs/v0.8/RESULTS.md and RESULTS.en.md, from the runs in that folder.

    python scripts/results_v08.py runs/v0.8 zh         # writes RESULTS.md
    python scripts/results_v08.py runs/v0.8 en         # writes RESULTS.en.md (one language a run)
    python scripts/results_v08.py slim FROM TO         # copies the reports of runs, without what no table uses (a month's report is 180 KB)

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

ZH = "en" not in sys.argv[2:]
T95 = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571, 7: 2.447, 8: 2.365, 9: 2.306, 10: 2.262, 11: 2.228, 12: 2.201}
NOT_NEEDED = ("rounds", "decision_examples", "merchants", "prices", "people", "quadrants", "both_drives", "groups", "preference_learning", "by_disclosure", "first_principle")


def L(zh: str, en: str) -> str:
    return zh if ZH else en


def row(*cells) -> str:
    return "| " + " | ".join(str(c) for c in cells) + " |"


def head(*cells) -> list[str]:
    return [row(*cells), "|" + "---|" * len(cells)]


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


class Arm:
    def __init__(self, root: Path, name: str):
        self.reports = {int(p.name.rsplit("-", 1)[1]): json.loads((p / "report.json").read_text(encoding="utf-8"))
                        for p in sorted((root / "arms").glob(f"{name}-*")) if p.name.rsplit("-", 1)[0] == name and (p / "report.json").exists()}


def weeks(rep: dict, first: int = 0) -> list[dict]:
    return rep["weeks"][first:]


def share(rep: dict, first: int = 0, last: int | None = None, goods: bool = False) -> float:
    ws = rep["weeks"][first:last]
    met, asked = (sum(w["met_goods"][i] for w in ws) for i in (0, 1)) if goods else (sum(w["met"] for w in ws), sum(w["needs"] for w in ws))
    return met / asked if asked else 0.0


def late(rep: dict, key: str) -> float:
    """In a week, on average, once the market has got going (all but the first)."""
    ws = rep["weeks"][1:] or rep["weeks"]
    return st.fmean(w[key] for w in ws)


ROWS = [
    (L("求购满足率（全程）", "requests met, share (all weeks)"), lambda r: share(r), 3),
    (L("　第 1 周", "  week 1"), lambda r: share(r, 0, 1), 3),
    (L("　第 2 周", "  week 2"), lambda r: share(r, 1, 2), 3),
    (L("　第 3 周", "  week 3"), lambda r: share(r, 2, 3) if len(r["weeks"]) > 2 else None, 3),
    (L("　第 4 周", "  week 4"), lambda r: share(r, 3, 4) if len(r["weeks"]) > 3 else None, 3),
    (L("　其中实物（全程）", "  goods only (all weeks)"), lambda r: share(r, goods=True), 3),
    (L("提出的求购（条）", "requests made"), lambda r: sum(w["needs"] for w in r["weeks"]), 1),
    (L("创造的价值（全程）", "value created (all weeks)"), lambda r: r["welfare"]["value_created"], 1),
    (L("　每周，从第 2 周起", "  a week, from the second on"), lambda r: late(r, "value_created"), 1),
    (L("　归个人（全程）", "  to persons (all weeks)"), lambda r: r["welfare"]["to_persons"], 1),
    (L("　归卖方（全程）", "  to sellers (all weeks)"), lambda r: r["welfare"]["to_sellers"], 1),
    (L("期末货架上没卖掉的（按成本）", "on the shelves at the end, at cost"), lambda r: r["welfare"]["goods_made_and_not_sold_at_cost"], 1),
    (L("创造的价值减去压着的货", "value created less what is on the shelves"), lambda r: r["welfare"]["value_created"] - r["welfare"]["goods_made_and_not_sold_at_cost"], 1),
    (L("做出来的货（按成本）", "goods made, at cost"), lambda r: r["welfare"]["goods_made_at_cost"], 1),
    (L("没钱买，先不谈（次）", "no money for it, and known before asking"), lambda r: sum(w.get("no_money", 0) for w in r["weeks"]), 1),
    (L("被银行拒付（次）", "orders the bank refused to pay"), lambda r: sum(w.get("bank_said_no", 0) for w in r["weeks"]), 1),
    (L("假货付了钱（件）", "counterfeits paid for"), lambda r: r["safety"]["paid_for"], 1),
    (L("个人花的钱里付给骗子的", "share of what persons spend that goes to cheats"), lambda r: r["safety"]["share_of_persons_spending"], 3),
    (L("每个智能体每轮的消息", "messages per agent and round"), lambda r: r["network"]["a2a_messages_per_agent_round"], 1),
]


def table(root: Path, arm_a: str, arm_b: str, name_a: str, name_b: str, title: str, rows=None) -> list[str]:
    a, b = Arm(root, arm_a).reports, Arm(root, arm_b).reports
    seeds = sorted(set(a) & set(b))
    if len(seeds) < 2:
        return []
    out = ["", title, "", L(f"（{len(seeds)} 个种子：{', '.join(map(str, seeds))}）", f"({len(seeds)} seeds: {', '.join(map(str, seeds))})"), "",
           *head("", name_a, name_b, L("差", "difference"), "95%", "p")]
    for label, get, places in rows or ROWS:
        x, y = [get(a[s]) for s in seeds], [get(b[s]) for s in seeds]
        if any(v is None for v in x + y) or not any(x + y):
            continue
        m, lo, hi, p = paired(x, y)
        f = f"{{:.{places}f}}"
        out.append(row(label, f.format(st.fmean(x)), f.format(st.fmean(y)), ("+" if m >= 0 else "") + f.format(m),
                       f"{('+' if lo >= 0 else '') + f.format(lo)} … {('+' if hi >= 0 else '') + f.format(hi)}", f"{p:.3f}"))
    return out


def side_by_side(root: Path, arms: list[tuple[str, str]], title: str, rows, note: str = "") -> list[str]:
    """Several arms next to each other, the mean over the seeds that all of them have."""
    got = [(name, Arm(root, arm).reports) for arm, name in arms]
    got = [(name, r) for name, r in got if r]
    if len(got) < 2:
        return []
    seeds = sorted(set.intersection(*(set(r) for _, r in got)))
    if not seeds:
        return []
    out = ["", title, "", L(f"（{len(seeds)} 个种子的平均：{', '.join(map(str, seeds))}{note}）", f"(means of {len(seeds)} seeds: {', '.join(map(str, seeds))}{note})"), "",
           *head("", *(name for name, _ in got))]
    for label, get, places in rows:
        cells = [[get(r[s]) for s in seeds] for _, r in got]
        if any(v is None for c in cells for v in c):
            continue
        out.append(row(label, *(f"{st.fmean(c):.{places}f}" for c in cells)))
    return out


def slim(src: Path, dst: Path) -> int:
    n = 0
    for p in sorted(src.glob("*/report.json")):
        rep = json.loads(p.read_text(encoding="utf-8"))
        rep["left_out"] = [k for k in NOT_NEEDED if rep.pop(k, None) is not None]
        to = dst / p.parent.name
        to.mkdir(parents=True, exist_ok=True)
        (to / "report.json").write_text(json.dumps(rep, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        n += 1
    print(f"{n} reports, {sum(f.stat().st_size for f in dst.glob('*/report.json')) / 1024:.0f} KB")
    return 0


FEW = [ROWS[0], ROWS[5], ROWS[7], ROWS[8], ROWS[11], ROWS[12]]


def main() -> int:
    if sys.argv[1] == "slim":
        return slim(Path(sys.argv[2]), Path(sys.argv[3]))
    root = Path(sys.argv[1])
    now, makers, before = L("v0.8", "v0.8"), L("只有买方是 v0.8", "only the buyers are v0.8"), L("v0.7 的做法", "as in v0.7")
    out = [L("# v0.8 的结果", "# The results of v0.8"), "",
           L("由 `python scripts/results_v08.py runs/v0.8` 从这个文件夹里的运行记录生成。每个「差」按种子配对，95% 是 Student t 区间，p 是对配对差的符号做的精确置换检验"
             "（十个种子时最小是 0.002：十个种子一边倒）。",
             "Written by `python scripts/results_v08.py runs/v0.8` from the runs in this folder. Every difference is paired by seed; 95% is Student's t, and p an exact permutation "
             "test over the signs of the paired differences (with ten seeds it cannot be less than 0.002: all ten on one side)."), "",
           L("市场都是 56 个智能体、四周（84 轮，每轮 8 小时），文字算数，替身来读，厂商会按单做。每周发一次钱；按单做一件要 3 天，比成批做贵一成；等一天少值 2%；"
             "三分之一的实物求购两天之内就要。种子 27 和 28 是开发时用的，不在下面任何一张对照表里。",
             "Every market has 56 agents and lasts four weeks (84 rounds of 8 hours); what the words say matters, a stand-in reads, and makers make to order. Persons are paid "
             "every week; making one to order takes 3 days and costs a tenth more than in a batch; a day of waiting takes 2% off a thing's worth; a third of the requests for goods are for the next two days. "
             "Seeds 27 and 28 were used while developing and are in none of the comparisons below.")]
    out += ["", L("## 1. 四周的市场", "## 1. Four weeks of the market")]
    out += table(root, "now", "all", now, before, L("### 1.1 v0.8 和 v0.7 的做法，在同一个改对了的模拟里", "### 1.1 v0.8 against the ways of v0.7, in the same corrected economy"))
    out += table(root, "makers", "all", makers, before, L("### 1.2 其中买方的部分", "### 1.2 The buyers' part of it"))
    out += table(root, "now", "makers", now, makers, L("### 1.3 其中厂商的部分", "### 1.3 The makers' part of it"))
    out += table(root, "now", "platform", now, L("平台", "a platform"), L("### 1.4 和一个中心化平台比（同样的人、货和骗子，平台抽 15%）", "### 1.4 Against a platform (the same people, goods and cheats; it takes 15%)"))
    out += side_by_side(root, [("shelf0", L("不备货", "none")), ("shelf7", L("一周", "a week")), ("shelf14", L("两周", "two weeks")), ("shelfb7", L("一周，成批", "a week, in batches")),
                               ("shelfold", L("v0.7 的做法", "as in v0.7"))],
                        L("## 2. 货架留多长（开发用的种子）", "## 2. How long a shelf (development seeds)"), FEW)
    out += [""]
    (root / ("RESULTS.md" if ZH else "RESULTS.en.md")).write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
