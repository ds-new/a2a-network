"""Compare simulation runs seed by seed.

    python -m agora.sim.compare runs/v0.3                 # every comparison against runs/v0.3/full
    python -m agora.sim.compare runs/v0.3 --base full --md runs/v0.3/COMPARISON.md

Each comparison turns one part of the mechanism off and reuses the same random seeds, so the right
statistic is the paired difference (comparison minus base, per seed). With five seeds a difference is
called distinguishable from noise only when |t| exceeds 2.78 (two-sided 5% for 4 degrees of freedom);
everything else is reported as "within noise", however large the means look.

A table tests some two dozen measures at once, so at 5% each about one row per table would "differ" by
chance alone. The last column therefore also says whether the row survives Holm's correction over the rows
of its table. Rows that differ only before the correction are leads, not findings.
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
from pathlib import Path

from .run import headline

ALPHA = 0.05


def _betacf(a: float, b: float, x: float) -> float:
    """Continued fraction of the incomplete beta function (modified Lentz)."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return h


def _betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta function I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b


def t_pvalue(t: float, df: int) -> float:
    """Two-sided p-value of Student's t with df degrees of freedom."""
    if df < 1:
        return 1.0
    if math.isinf(t):
        return 0.0
    return _betainc(df / 2.0, 0.5, df / (df + t * t))


def t_critical(df: int, alpha: float = ALPHA) -> float:
    """Two-sided critical value of Student's t (bisection on the p-value)."""
    lo, hi = 0.0, 1e3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_pvalue(mid, df) > alpha else (lo, mid)
    return hi


def holm(pvalues: list[float], alpha: float = ALPHA) -> list[bool]:
    """Holm's step-down procedure: which of these tests still reject when taken as one family."""
    order = sorted(range(len(pvalues)), key=lambda i: pvalues[i])
    keep, m = [False] * len(pvalues), len(pvalues)
    for rank, i in enumerate(order):
        if pvalues[i] > alpha / (m - rank):
            break
        keep[i] = True
    return keep


METRICS = [
    ("deals", "completed deals", 1),
    ("gmv", "value of deals", 0),
    ("need_fulfilment", "persons' needs met", 3),
    ("persons_surplus", "persons' surplus", 0),
    ("makers_margin_on_goods_sold", "makers' margin on goods sold", 0),
    ("deals_first_seller_push", "deals begun by a seller's approach", 1),
    ("deals_first_buyer_pull", "deals begun by a buyer's search", 1),
    ("deals_first_friend", "deals begun by a friend's forward", 1),
    ("deals_first_reviewer", "deals begun by a reviewer's endorsement", 1),
    ("proposals_sent", "proposals sent", 0),
    ("proposal_acceptance", "share of proposals let through", 3),
    ("a2a_messages", "A2A messages", 0),
    ("input_orders", "input orders (supply chain)", 1),
    ("production_blocked", "production runs blocked for lack of inputs", 1),
    ("input_discount_off_list", "discount off list on inputs", 3),
    ("makers_units_sold", "units makers sold", 0),
    ("makers_units_unsold", "units makers hold unsold at the end", 0),
    ("makers_unsold_at_cost", "cost of what makers hold unsold", 0),
    ("mean_true_quality_bought", "true quality of goods bought for needs", 3),
    ("share_bought_with_test_results", "share bought with test results in hand", 3),
    ("bought_via_reviewer_endorsement", "bought through a reviewer's endorsement", 1),
    ("refunded_need_purchases", "need purchases refunded", 1),
    ("deals_refunded", "deals refunded (all)", 1),
    ("paid_out_to_bad_actors", "paid by honest agents to bad actors", 2),
    ("x.positive_rate", "liked, with X skills", 3),
    ("no_x.positive_rate", "liked, base skills", 3),
    ("x.surplus_per_consumer", "surplus per person, with X skills", 1),
    ("no_x.surplus_per_consumer", "surplus per person, base skills", 1),
]


def load(folder: Path) -> dict[int, dict]:
    """seed -> headline numbers of that run."""
    out = {}
    for f in sorted(folder.glob("seed*/report.json")):
        rep = json.loads(f.read_text())
        out[rep["config"]["seed"]] = headline(rep)
    if not out and (folder / "report.json").exists():
        rep = json.loads((folder / "report.json").read_text())
        out[rep["config"]["seed"]] = headline(rep)
    return out


def paired(base: dict[int, dict], other: dict[int, dict], key: str) -> dict | None:
    seeds = [s for s in sorted(base) if s in other and base[s].get(key) is not None and other[s].get(key) is not None]
    if not seeds:
        return None
    b, o = [base[s][key] for s in seeds], [other[s][key] for s in seeds]
    diffs = [y - x for x, y in zip(b, o)]
    n = len(diffs)
    mean = statistics.fmean(diffs)
    sd = statistics.stdev(diffs) if n > 1 else 0.0
    t = mean / (sd / math.sqrt(n)) if sd > 0 else (math.inf if mean else 0.0)
    p = t_pvalue(t, n - 1) if n > 1 else 1.0
    return {"n": n, "base": statistics.fmean(b), "other": statistics.fmean(o), "diff": mean, "sd": sd, "t": t,
            "p": p, "distinguishable": n > 1 and p < ALPHA}


def fmt(v: float, digits: int) -> str:
    return f"{v:.{digits}f}"


def table(base_name: str, name: str, base: dict[int, dict], other: dict[int, dict]) -> list[str]:
    lines = [f"### {name} vs {base_name}", "",
             f"| measure | seeds | {base_name} | {name} | paired difference (sd) | t | p | verdict |",
             "|---|---|---|---|---|---|---|---|"]
    rows = [(label, digits, p) for key, label, digits in METRICS if (p := paired(base, other, key)) is not None]
    tested = [i for i, (_, _, p) in enumerate(rows) if not (p["diff"] == 0 and p["sd"] == 0) and p["n"] > 1]
    survives = dict(zip(tested, holm([rows[i][2]["p"] for i in tested])))
    for i, (label, digits, p) in enumerate(rows):
        t = "inf" if math.isinf(p["t"]) else f"{p['t']:.1f}"
        pv = f"{p['p']:.3f}" if p["p"] >= 0.001 else "<0.001"
        if p["diff"] == 0 and p["sd"] == 0:
            verdict, t, pv = "identical", "-", "-"
        elif survives.get(i):
            verdict = "differs (also after Holm's correction)"
        elif p["distinguishable"]:
            verdict = "differs at 5% taken alone; not after correction"
        else:
            verdict = "within noise"
        lines.append(f"| {label} | {p['n']} | {fmt(p['base'], digits)} | {fmt(p['other'], digits)} | "
                     f"{p['diff']:+.{digits}f} ({fmt(p['sd'], digits)}) | {t} | {pv} | {verdict} |")
    return lines + [""]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", help="folder holding one sub-folder per comparison, each with seedN/report.json")
    ap.add_argument("--base", default="full")
    ap.add_argument("--md", help="also write the tables to this markdown file")
    args = ap.parse_args()
    root = Path(args.root)
    base = load(root / args.base)
    if not base:
        raise SystemExit(f"no reports under {root / args.base}")
    seeds = sorted(base)
    out = [f"# Paired comparisons against `{args.base}`", "",
           f"Seeds {seeds}. Each row is the mean over the seeds both runs have a value for (column \"seeds\"); the "
           f"difference is paired by seed. With {len(seeds)} seeds, a row differs at 5% taken alone when "
           f"|t| > {t_critical(len(seeds) - 1):.2f}. Each table tests many measures at once, so the verdict also says "
           "whether the row survives Holm's correction over the rows of its table; a row that differs only before "
           "the correction is a lead, not a finding. All numbers come from a synthetic economy.", ""]
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and p.name != args.base):
        other = load(folder)
        if other:
            out += table(args.base, folder.name, base, other)
    text = "\n".join(out)
    print(text)
    if args.md:
        Path(args.md).write_text(text + "\n")


if __name__ == "__main__":
    main()
