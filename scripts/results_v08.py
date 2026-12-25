"""The tables of runs/v0.8/RESULTS.md and RESULTS.en.md, from the runs in that folder.

    python scripts/results_v08.py runs/v0.8 zh         # writes RESULTS.md
    python scripts/results_v08.py runs/v0.8 en         # writes RESULTS.en.md (one language a run)
    python scripts/results_v08.py runs/v0.8 zh --into README.md      # ... and puts four short tables between the lines <!-- table: v08-... --> and <!-- /table --> of that file
    python scripts/results_v08.py slim FROM TO         # copies the reports of runs, without what no table uses (a month's report is 180 KB)

Nothing in them is typed by hand: a number that is not in the runs is not in the tables. Every "difference" is paired by seed; the interval
is Student's t at 95%, and p comes from an exact permutation test over the signs of the paired differences (2^10 = 1024 ways for ten seeds).
"""

from __future__ import annotations

import itertools
import json
import math
import re
import statistics as st
import sys
from collections import Counter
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


# (what persons paid, less what the things cost to make: a margin before the escrow's one percent and what referrers get)
SELLERS = [(L("　　老实的卖家赚的", "    honest sellers' margin"), lambda r: (r.get("margins") or {}).get("honest"), 1),
           (L("　　骗子赚的", "    cheats' margin"), lambda r: (r.get("margins") or {}).get("cheats"), 1)]
MAIN = [*ROWS[:11], *SELLERS, *ROWS[11:]]


def part(kind: str, i: int):
    return lambda r: (r.get("parts") or {}).get(kind, [None, None])[i]


# (worth what a person thinks it is worth, less what it cost to make: for a fake that is less than nothing)
PARTS = [(L("老实卖家的实物，留下的件数", "honest goods that were kept"), part("goods", 0), 1),
         (L("　为求购买的", "  bought for a request"), part("goods_need", 0), 1), (L("　逛的时候看上的", "  seen while looking around"), part("goods_seen", 0), 1),
         (L("　它们创造的价值", "  the value they created"), part("goods", 1), 1),
         (L("假货，付了钱也没退的件数", "fakes that were paid for and kept"), part("fakes", 0), 1), (L("　它们「创造」的价值（值的减去做它的成本）", "  the value they \"created\" (what they are worth less what they cost to make)"), part("fakes", 1), 1),
         (L("文字，份数", "texts"), part("texts", 0), 1), (L("　它们创造的价值", "  the value they created"), part("texts", 1), 1),
         (L("个人付给老实卖家的（实物）", "paid by persons for honest goods"), part("goods", 2), 1), (L("个人付给骗子的（实物）", "paid by persons for fakes"), part("fakes", 2), 1)]


# (how much better off persons are: what the things are worth to them, less what they paid)
PERSONS = [(L("　　为求购买的", "    from what they had asked for"), lambda r: (r.get("persons") or {}).get("needs"), 1),
           (L("　　逛的时候看上的", "    from what they saw while looking around"), lambda r: (r.get("persons") or {}).get("browsing"), 1)]


def safety(key: str):
    return lambda r: r["safety"].get(key)


SAFETY = [(L("下了单的假货（件）", "fakes ordered"), safety("counterfeits_ordered"), 1), (L("　到手就认出来，退掉的", "  recognized on arrival, and sent back"), safety("recognized_on_arrival"), 1),
          (L("　先用的两天半里发现，退掉的", "  found out within the two and a half days, and sent back"), safety("found_out_in_time"), 1), (L("　付了钱的", "  paid for"), safety("paid_for"), 1),
          (L("　　其中后来才发现的", "    of these, found out later"), safety("found_out_later"), 1), (L("老实卖家的货，被退回去的（件）", "honest goods that were sent back"), safety("honest_goods_sent_back"), 1),
          (L("　其中逛的时候买的", "  of these, bought while looking around"), part("back_seen", 0), 1),
          (L("老实的卖家被人拉黑（次）", "honest sellers blocked by somebody (times)"), safety("honest_sellers_blocked"), 1),
          (L("被标注方警告过的老实卖家（家）", "honest sellers that a labeler warned of"), safety("honest_sellers_labelled"), 1)]
PLATFORM = [*ROWS[:5], *ROWS[6:10], (L("　归平台（全程）", "  to the platform (all weeks)"), lambda r: r["welfare"]["to_platform"], 1), *ROWS[10:12], *ROWS[16:]]


def table(root: Path, arm_a: str, arm_b: str, name_a: str, name_b: str, title: str = "", rows=None) -> list[str]:
    a, b = Arm(root, arm_a).reports, Arm(root, arm_b).reports
    seeds = sorted(set(a) & set(b))
    if len(seeds) < 2:
        return []
    out = ["", title, "", L(f"（{len(seeds)} 个种子：{', '.join(map(str, seeds))}）", f"({len(seeds)} seeds: {', '.join(map(str, seeds))})"), "",
           *head("", name_a, name_b, L("差", "difference"), "95%", "p")]
    for label, get, places in rows or MAIN:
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


def without(root: Path, base: tuple[str, str], others: list[tuple[str, str]], title: str, rows) -> list[str]:
    """What is lost without something: the mean of the arm that has everything, and next to it, for every other arm, its mean and the paired difference."""
    whole, got = Arm(root, base[0]).reports, [(name, Arm(root, arm).reports) for arm, name in others]
    got = [(name, r) for name, r in got if r]
    seeds = sorted(set(whole).intersection(*(set(r) for _, r in got))) if got else []
    if len(seeds) < 2:
        return []
    out = ["", title, "", L(f"（{len(seeds)} 个种子：{', '.join(map(str, seeds))}；括号里是和第一列的差，按种子配对，和它的 95% 区间）",
                            f"({len(seeds)} seeds: {', '.join(map(str, seeds))}; in brackets the difference from the first column, paired by seed, and its 95% interval)"), "",
           *head("", base[1], *(name for name, _ in got))]
    for label, get, places in rows:
        x = [get(whole[s]) for s in seeds]
        ys = [[get(r[s]) for s in seeds] for _, r in got]
        if any(v is None for v in itertools.chain(x, *ys)):
            continue
        f, cells = f"{{:.{places}f}}", []
        for y in ys:
            m, lo, hi, _ = paired(y, x)
            cells.append(f"{f.format(st.fmean(y))} ({'+' if m >= 0 else ''}{f.format(m)}; {'+' if lo >= 0 else ''}{f.format(lo)} … {'+' if hi >= 0 else ''}{f.format(hi)})")
        out.append(row(label, f.format(st.fmean(x)), *cells))
    return out


# (what goes over the wire needs no carrier: for the days in which one is away only goods are counted)
AWAY = [(L("托管方不在（第 8、9 天）", "an escrow away (days 8 and 9)"), 21, 27, False), (L("银行不在（第 10、11 天）", "a bank away (days 10 and 11)"), 27, 33, False),
        (L("承运方不在（第 12、13 天），只算实物", "a carrier away (days 12 and 13), goods only"), 33, 39, True), (L("第一周（都在）", "the first week (nobody away)"), 0, 21, False)]


def by_round(folder: Path) -> dict:
    """What ``World.report`` says under ``requests`` and ``bought``, for runs made before it did (they kept their requests and their deals beside the report)."""
    out: dict = {}
    if (folder / "needs.json").exists():
        out["requests"] = [[n["round"], int(n["kind"] == "physical"), round((n["satisfied"] - n["created"]) / 3600, 1) if "satisfied" in n else None]
                           for n in json.loads((folder / "needs.json").read_text(encoding="utf-8"))]
    if (folder / "deals.json").exists():
        rounds: dict = {}
        for d in json.loads((folder / "deals.json").read_text(encoding="utf-8")):
            if d["buyer_role"] == "person" and d["status"] == "completed":
                r = rounds.setdefault(d["round"], [0, 0.0])
                r[0] += 1
                r[1] = round(r[1] + d["worth"] - ((d["cost"] or 0.0) * d["quantity"] if d["kind"] == "physical" else 0.0), 2)
        out["bought"] = {str(k): v for k, v in sorted(rounds.items())}
        out["bought_goods"] = dict(sorted(Counter(str(d["round"]) for d in json.loads((folder / "deals.json").read_text(encoding="utf-8"))
                                                  if d["buyer_role"] == "person" and d["status"] == "completed" and d["kind"] == "physical").items(), key=lambda x: int(x[0])))
    return out


def margins(folder: Path) -> dict:
    """What honest sellers and cheats made of what persons bought and kept, and what honest goods, fakes and texts each came to: how many, the value
    created, what was paid (from the deals beside the report; the report itself does not tell them apart)."""
    if not (folder / "deals.json").exists():
        return {}
    out = {"honest": 0.0, "cheats": 0.0}
    parts = {k: [0, 0.0, 0.0] for k in ("goods", "goods_need", "goods_seen", "fakes", "texts", "back_seen")}
    for d in json.loads((folder / "deals.json").read_text(encoding="utf-8")):
        if d["buyer_role"] != "person":
            continue
        goods, need = d["kind"] == "physical", d["why"] == "need"
        cost = (d["cost"] or 0.0) * d["quantity"] if goods else 0.0
        if d["status"] == "completed":
            out["honest" if d["honest"] else "cheats"] += d["amount"] - cost
            into_ = ["texts"] if not goods else ["fakes"] if not d["honest"] else ["goods", "goods_need" if need else "goods_seen"]
        else:
            into_ = ["back_seen"] if d["status"] == "refunded" and goods and d["honest"] and not need else []
        for p in into_:
            for i, x in enumerate((d["quantity"], (d["worth"] or 0.0) - cost, d["amount"])):
                parts[p][i] += x
    return {"margins": {k: round(v, 2) for k, v in out.items()}, "parts": {k: [n, round(v, 2), round(paid, 2)] for k, (n, v, paid) in parts.items()}}


def outage(root: Path, arms: list[tuple[str, str]], title: str, short: bool = False) -> list[str]:
    got = [(name, Arm(root, arm).reports) for arm, name in arms]
    got = [(name, r) for name, r in got if r]
    if len(got) < 2:
        return []
    seeds = sorted(set.intersection(*(set(r) for _, r in got)))
    out = ["", title, "", L(f"（{len(seeds)} 个种子的合计：{', '.join(map(str, seeds))}）", f"(sums over {len(seeds)} seeds: {', '.join(map(str, seeds))})"), "", *head("", *(name for name, _ in got))]
    for label, a, b, goods in AWAY[:3] if short else AWAY:
        def of(r, a=a, b=b, goods=goods):
            asked = [x for s in seeds for x in r[s]["requests"] if a <= x[0] < b and x[1] >= goods]
            met = [x[2] for x in asked if x[2] is not None]
            deals = sum(v if goods else v[0] for s in seeds for k, v in r[s]["bought_goods" if goods else "bought"].items() if a <= int(k) < b)
            return len(met), len(asked), sum(x < 24 for x in met), deals
        rows = [of(r) for _, r in got]
        out.append(row(label + L("：下单买了的东西（件）", ": things ordered by persons, and kept"), *(str(d) for _, _, _, d in rows)))
        if not short:
            out.append(row(L("　满足的求购", "  requests met"), *(f"{m} / {n} ({m / max(1, n):.0%})" for m, n, _, _ in rows)))
        out.append(row(L("　一天之内满足的求购", "  requests met within a day"), *(f"{h} / {n} ({h / max(1, n):.0%})" for _, n, h, _ in rows)))
    out.append(row(L("两周创造的价值（每个种子平均）", "value created in the two weeks (mean of the seeds)"), *(f"{st.fmean(r[s]['welfare']['value_created'] for s in seeds):.0f}" for _, r in got)))
    if not short:
        out.append(row(L("钱分文不差、期末没有留在托管里的", "money conserved, and nothing left with an escrow"),
                       *(f"{sum(r[s]['totals']['money_conserved'] and not r[s]['totals']['held_in_escrow_at_end'] for s in seeds)} / {len(seeds)}" for _, r in got)))
    return out


def by_opus(root: Path) -> list[str]:
    """Two weeks in which every agent reads with Opus 5.6, next to the same two weeks read by the stand-in, and by nobody; and what became of each reading."""
    folder = root / "week-reads"
    if not (folder / "report" / "report.json").exists():
        return []
    reps = [(L("Opus 5.6 来读", "read by Opus 5.6"), json.loads((folder / "report" / "report.json").read_text(encoding="utf-8")))]
    for arm, name in (("standin2w", L("替身来读", "read by the stand-in")), ("nomodel2w", L("不会读，看品类和价格", "nobody reads: by category and price"))):
        reps += [(name, r) for r in Arm(root, arm).reports.values()]
    rows = [ROWS[0], ROWS[5], ROWS[7], ROWS[9], ROWS[10], ROWS[11], (L("买了不是要的东西（退回去的，和退不掉的文章）", "bought, and not what was asked for (sent back, or an article that cannot be)"),
             lambda r: r["words"].get("sent_back_not_what_was_asked_for", 0) + r["words"].get("read_and_paid_for_not_what_was_asked_for", 0), 0),
            (L("拿不准，拿去问人的（次）", "not sure, and the person was asked"), lambda r: r["words"].get("asked_about", 0), 0),
            (L("照求购做出来的（件）", "things made as a request had asked"), lambda r: r["words"].get("made_as_asked", 0), 0),
            (L("问模型的次数（买方 + 卖方）", "questions to the model (buyers + sellers)"), lambda r: r["words"].get("questions_to_the_model", 0) + r["words"].get("sellers_questions", 0), 0)]
    out = ["", L("## 4. 由 Opus 5.6 来读：两周，没见过的种子 51，56 个智能体人人都用它", "## 4. Read by Opus 5.6: two weeks, seed 51 (not used before), all 56 agents"), "",
           L("（一个种子，两周：看得出读得对不对，看不出小的差别。）", "(One seed, two weeks: enough to tell whether it reads well, not for small differences.)"), "", *head("", *(n for n, _ in reps))]
    out += [row(label, *(f"{get(r):.{places}f}" for _, r in reps)) for label, get, places in rows]
    if (folder / "how_it_read.json").exists():
        how = json.loads((folder / "how_it_read.json").read_text(encoding="utf-8"))
        names = {"meets every point": L("每一条都符合", "meets every point"), "misses one point": L("差一条", "misses one point"), "misses more": L("差几条", "misses more"),
                 "another kind of thing": L("根本是另一种东西", "another kind of thing"), "buyers": L("买方读报价", "buyers reading offers"), "sellers": L("卖方读求购", "sellers reading requests")}
        out += ["", L("每一次读（`python scripts/how_it_read.py runs/v0.8/week-reads --seed 51 --weeks 2`）和真相对照：", "Every reading against what is true (`python scripts/how_it_read.py runs/v0.8/week-reads --seed 51 --weeks 2`):"), "",
                *head("", L("它说「符合」", "it said \"fits\""), L("它说「有一条没写明，问人」", "it said \"a point is left open, ask\""), L("它说「不是」", "it said \"no\""))]
        out += [row(f"{names[who]}: {names[is_]}", n["fits"], n["open"], n["no"]) for who, t in how["readings"].items() for is_, n in t.items() if sum(n.values())]
        right, all_ = sum(m["times"] for m in how["makers"] if m["made"] == ("what was asked for" if m["what"] == "can be made here" else "nothing")), sum(m["times"] for m in how["makers"])
        out += ["", L(f"没人有货的求购，拿给厂商的模型看「能不能照着做一件」：{all_} 次，对了 {right} 次。", f"Requests that nobody could meet, shown to a maker's model (\"can you make that?\"): {all_}, of which right: {right}.")]
    return out


def slim(src: Path, dst: Path) -> int:
    n = 0
    for p in sorted(src.glob("*/report.json")):
        rep = json.loads(p.read_text(encoding="utf-8"))
        first = rep.get("first_principle") or {}
        rep["persons"] = {k: first.get(f"persons_surplus_from_{k}") for k in ("needs", "browsing")}
        rep["left_out"] = [k for k in NOT_NEEDED if rep.pop(k, None) is not None]
        rep.update({k: v for k, v in by_round(p.parent).items() if k not in rep})
        rep.update(margins(p.parent))
        if not rep["config"].get("down"):                  # (only the table about services that were away looks at single rounds)
            for k in ("requests", "bought", "bought_goods") if "banks" not in rep["config"] or rep["config"]["banks"] == 1 else ():
                rep.pop(k, None)
        to = dst / p.parent.name
        to.mkdir(parents=True, exist_ok=True)
        (to / "report.json").write_text(json.dumps(rep, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        n += 1
    print(f"{n} reports, {sum(f.stat().st_size for f in dst.glob('*/report.json')) / 1024:.0f} KB")
    return 0


FEW = [ROWS[0], ROWS[5], ROWS[7], ROWS[8], ROWS[11], ROWS[12]]


def into(path: Path, tables: dict[str, list[str]]) -> None:
    def put(m: re.Match) -> str:
        return f"<!-- table: {m[1]} -->\n" + "\n".join(tables[m[1]]).strip() + "\n<!-- /table -->" if tables.get(m[1]) else m[0]
    path.write_text(re.sub(r"<!-- table: ([\w-]+) -->\n.*?<!-- /table -->", put, path.read_text(encoding="utf-8"), flags=re.S), encoding="utf-8")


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
    out += table(root, "now", "all", now, before, L("#### 多出来的价值从哪里来", "#### Where the additional value comes from"), PARTS)
    out += table(root, "now", "all", now, before, L("#### 假货，和受牵连的老实卖家", "#### Fakes, and the honest sellers who suffer from them"), SAFETY)
    out += table(root, "makers", "all", makers, before, L("### 1.2 其中买方的部分", "### 1.2 The buyers' part of it"))
    out += table(root, "now", "makers", now, makers, L("### 1.3 其中厂商的部分", "### 1.3 The makers' part of it"))
    out += side_by_side(root, [("all", before), ("makers", makers), ("now", now)], L("#### 三组并排", "#### The three side by side"),
                        [ROWS[0], ROWS[7], (L("老实卖家的实物：为求购买的（件）", "honest goods bought for a request"), part("goods_need", 0), 1),
                         (L("老实卖家的实物：逛的时候看上的（件）", "honest goods seen while looking around"), part("goods_seen", 0), 1), PARTS[4], ROWS[17], ROWS[11]])
    out += table(root, "net", "platform", L("网络", "the network"), L("平台", "a platform"),
                 L("### 1.4 和一个中心化平台比（同样的人、货和骗子，平台抽 15%；需求只说品类，不用读，也没有按单做）",
                   "### 1.4 Against a platform (the same people, goods and cheats; it takes 15%; requests name a category, nobody has to read and nothing is made to order)"), PLATFORM)
    waits = [("sellers-wait", L("卖方不主动，有人问才答", "sellers wait to be asked")), ("buyers-wait", L("买方不主动，只看送来的", "buyers wait for what is brought"))]
    both = ("net", L("两边都主动", "both take the initiative"))
    out += without(root, both, waits, L("### 1.5 第一原则：拿走一方的主动（和 1.4 同样的市场，四周）", "### 1.5 The first principle: without the initiative of one side (the market of 1.4, four weeks)"),
                   [*(ROWS[j] for j in (0, 1, 4, 7, 9)), *PERSONS, *(ROWS[j] for j in (10, 11))])
    away = [("up", L("都在", "all there")), ("down", L("停过三家，会换路", "three were away; others are used")), ("downnf", L("停过三家，只等它们回来（v0.7 的做法）", "three were away; they are waited for (as in v0.7)"))]
    out += outage(root, away, L("## 2. 一家停了（两周，每一种两家）", "## 2. One is away (two weeks, two of each kind)"))
    guesses = [("atonce", L("什么都不用等", "nobody waits for anything")), ("lead7", L("做一件、一批都要 7 天", "making takes 7 days")), ("mixed", L("一批里各不相同的，每件按单独做算钱", "each piece of a mixed batch costs as much as one made alone"))]
    out += ["", L("## 3. 换掉拍脑袋定的假设", "## 3. Other assumptions than those that were guessed")]
    for i, (key, name) in enumerate(guesses, 1):
        other = f"{key}-all" if Arm(root, f"{key}-all").reports else "all"          # (what a mixed batch costs is no matter to makers who make none)
        out += table(root, f"{key}-now", other, now, before, f"### 3.{i} {name}", [ROWS[j] for j in (0, 5, 7, 8, 11)])
    out += by_opus(root)
    out += side_by_side(root, [("now", L("v0.8（同一款，各不相同）", "v0.8 (one line, all different)")), ("batches", L("一批一样", "batches of one thing")), ("noshelf", L("不备现货", "nothing on the shelf")),
                               ("full", L("v0.7 的备法", "as v0.7 did it")), ("all", before)],
                        L("## 5. 货架怎么备（种子 27、28，开发时用过的）", "## 5. What to keep on a shelf (seeds 27 and 28, used while developing)"), FEW) if (root / "arms" / "now-27").exists() else []
    out += [""]
    (root / ("RESULTS.md" if ZH else "RESULTS.en.md")).write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    if "--into" in sys.argv:
        short = {"v08-main": table(root, "now", "all", now, before, rows=[*(ROWS[j] for j in (0, 1, 4, 5, 7, 9, 10)), *SELLERS, *(ROWS[j] for j in (11, 16, 17))]),
                 "v08-platform": table(root, "net", "platform", L("网络", "the network"), L("平台，抽 15%", "a platform that takes 15%"), rows=[PLATFORM[j] for j in (0, 6, 8, 10, 9, 13, 14)]),
                 "v08-both": without(root, both, waits, "", [*(ROWS[j] for j in (0, 7, 9)), *PERSONS, ROWS[10]]), "v08-away": outage(root, away, "", short=True)}
        for name in sys.argv[sys.argv.index("--into") + 1:]:
            into(Path(name), short)
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
