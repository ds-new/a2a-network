#!/usr/bin/env python3
"""Put runs of different population sizes side by side.

    python scripts/scale_table.py "56=runs/v0.3/full" "100=runs/v0.3-100/full" > runs/v0.3-100/SCALE.md
    python scripts/scale_table.py --fit "30=runs/v0.3-100/sizes/30" "56=..." "100=..." "200=..."
    python scripts/scale_table.py --paired "as it is=runs/v0.3-100/full" "changed=runs/v0.3-100/whatif"

Each argument is ``label=folder``; the folder holds either ``seed*/report.json`` (several seeds: mean and sd)
or one ``report.json``. With ``--fit`` the labels are read as numbers of agents and the script also fits
``measure ~ agents ** k`` by least squares on the logs, to say how each cost grows with the population.
With ``--paired`` it takes two folders run on the same seeds and prints the difference per seed.
Every number comes from the report files; nothing is typed in by hand.
"""

from __future__ import annotations

import json
import math
import statistics
import sys
from pathlib import Path


def reports(folder: Path) -> list[dict]:
    files = sorted(folder.glob("seed*/report.json")) or [folder / "report.json"]
    return [json.loads(f.read_text()) for f in files]


def ms(vals: list[float], digits: int = 1) -> str:
    vals = [v for v in vals if v is not None]
    if not vals:
        return "-"
    if len(vals) == 1:
        return f"{vals[0]:.{digits}f}"
    return f"{statistics.fmean(vals):.{digits}f} ({statistics.stdev(vals):.{digits}f})"


def persons(r: dict) -> int:
    return r["config"]["consumers"]


def per_person_received(r: dict) -> float:
    """Offers that reached a person's agent, per person per round."""
    got = sum(g.get("received", 0) for rd in r["rounds"] for g in rd["groups"].values() if isinstance(g, dict))
    return got / max(1, persons(r)) / max(1, len(r["rounds"]))


def per_person_shown(r: dict) -> float:
    shown = sum(g.get("shown", 0) for rd in r["rounds"] for g in rd["groups"].values() if isinstance(g, dict))
    return shown / max(1, persons(r)) / max(1, len(r["rounds"]))


def rejected(r: dict, reason: str) -> int:
    return sum((g.get("reject_reasons") or {}).get(reason, 0)
               for rd in r["rounds"] for g in rd["groups"].values() if isinstance(g, dict))


MEASURES = [
    # (label, function of a report, digits, fit an exponent?)
    ("智能体总数", lambda r: r["agents"], 0, False),
    ("其中个人", persons, 0, False),
    ("两个驱动都开的智能体", lambda r: r["first_principle"]["agents_with_both_drives"], 0, False),
    ("成交笔数", lambda r: r["totals"]["deals_completed"], 1, True),
    ("成交额", lambda r: r["totals"]["gmv"], 0, True),
    ("每个智能体的成交笔数", lambda r: r["totals"]["deals_completed"] / r["agents"], 2, False),
    ("个人需求满足率", lambda r: r["first_principle"]["needs"]["fulfilment"], 3, False),
    ("个人人均消费者剩余", lambda r: r["first_principle"]["persons_surplus"] / max(1, persons(r)), 1, False),
    ("人均创造的价值", lambda r: r["welfare"]["value_created"] / max(1, persons(r)) if "welfare" in r else None, 1, False),
    ("退款笔数", lambda r: r["totals"]["deals_refunded"], 1, False),
    ("诚实买家付给坏人的钱", lambda r: (r.get("safety") or r["totals"]).get("paid_to_bad_actors", r["totals"]["paid_out_to_bad_actors"]), 2, False),
    ("A2A 消息数", lambda r: r["totals"]["a2a_messages"], 0, True),
    ("每个智能体的消息数", lambda r: r["totals"]["a2a_messages"] / r["agents"], 0, True),
    ("每个智能体每轮的流量（KB）", lambda r: r.get("network", {}).get("kilobytes_per_agent_round"), 0, True),
    ("每个智能体每轮验的签名", lambda r: r.get("network", {}).get("signatures_checked_per_agent_round"), 1, True),
    ("每个智能体手里的对象（平均）", lambda r: r.get("network", {}).get("objects_held", {}).get("mean"), 0, True),
    ("　其中个人的", lambda r: r.get("network", {}).get("objects_held_by_role", {}).get("person"), 0, True),
    ("全网一共有过的对象", lambda r: r.get("network", {}).get("distinct_objects"), 0, True),
    ("每个智能体认识的智能体（平均）", lambda r: r.get("network", {}).get("peers", {}).get("mean"), 0, True),
    ("每笔成交的消息数", lambda r: r["totals"]["a2a_messages"] / max(1, r["totals"]["deals_completed"]), 1, False),
    ("提议数（全部卖方）", lambda r: r["first_principle"]["seller_initiative"]["proposals_sent"], 0, True),
    ("诚实卖方的提议放行比例", lambda r: r["totals"]["honest_acceptance"], 3, False),
    ("每个个人每轮收到的条目", per_person_received, 1, True),
    ("每个个人每轮被展示的条目", per_person_shown, 2, False),
    ("发布的 Offer 数", lambda r: r["totals"]["offers_published"], 0, True),
    ("屏蔽次数", lambda r: r["totals"]["blocks"], 1, False),
    ("其中诚实卖方被屏蔽的次数", lambda r: sum(m["blocked_by"] for m in r["merchants"] if m.get("honest")), 1, True),
    ("群发假货的商家被多少个智能体屏蔽", lambda r: sum(m["blocked_by"] for m in r["merchants"]
                                        if m.get("honest") is False and m["role"] == "maker"), 1, False),
    ("因注意力额度用完而被拒的条目", lambda r: rejected(r, "attention-budget"), 0, True),
    ("制造商卖出的件数", lambda r: r["supply_chain"]["makers_units_sold"], 0, False),
    ("制造商期末货架上的件数", lambda r: r["supply_chain"]["makers_units_unsold"], 0, False),
    ("因缺投入而停产的次数", lambda r: r["supply_chain"]["production_blocked"], 1, False),
    ("单次运行耗时（秒，受机器负载影响）", lambda r: r["wall_seconds"], 0, True),
]


def fit(xs: list[float], ys: list[float]) -> tuple[float, float] | None:
    """Least squares of log y on log x: returns (exponent, r squared)."""
    pts = [(math.log(x), math.log(y)) for x, y in zip(xs, ys) if x > 0 and y and y > 0]
    if len(pts) < 3:
        return None
    mx, my = statistics.fmean(p[0] for p in pts), statistics.fmean(p[1] for p in pts)
    sxx = sum((p[0] - mx) ** 2 for p in pts)
    if sxx == 0:
        return None
    k = sum((p[0] - mx) * (p[1] - my) for p in pts) / sxx
    ss_tot = sum((p[1] - my) ** 2 for p in pts)
    ss_res = sum((p[1] - (my + k * (p[0] - mx))) ** 2 for p in pts)
    return k, (1 - ss_res / ss_tot if ss_tot else 1.0)


def paired_table(base: tuple[str, list[dict]], other: tuple[str, list[dict]]) -> str:
    """Two sets of runs on the same seeds: the difference per seed, and whether it stands out from noise."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from agora.sim.compare import t_pvalue  # noqa: PLC0415

    a = {r["config"]["seed"]: r for r in base[1]}
    b = {r["config"]["seed"]: r for r in other[1]}
    seeds = sorted(set(a) & set(b))
    out = ["<!-- generated by scripts/scale_table.py --paired -->", "",
           f"按随机种子配对（种子 {', '.join(map(str, seeds))}）。配对差 = 「{other[0]}」减「{base[0]}」，括号里是标准差；"
           "p 是配对 t 检验（双侧，没有做多重比较校正）。", "",
           f"| | {base[0]} | {other[0]} | 配对差 | p |", "|---|---|---|---|---|"]
    for name, fn, digits, _ in MEASURES:
        xs, ys = [fn(a[s]) for s in seeds], [fn(b[s]) for s in seeds]
        d = [y - x for x, y in zip(xs, ys)]
        if len(d) < 2:
            continue
        sd = statistics.stdev(d)
        if sd == 0:
            verdict = "-" if statistics.fmean(d) == 0 else "每个种子都相同"
        else:
            verdict = f"{t_pvalue(statistics.fmean(d) / (sd / math.sqrt(len(d))), len(d) - 1):.3f}"
        out.append(f"| {name} | {statistics.fmean(xs):.{digits}f} | {statistics.fmean(ys):.{digits}f} | "
                   f"{statistics.fmean(d):+.{digits}f} ({sd:.{digits}f}) | {verdict} |")
    return "\n".join(out)


def main() -> None:
    if "--paired" in sys.argv[1:]:
        pair = [a for a in sys.argv[1:] if a != "--paired"]
        cols = [(a.partition("=")[0], reports(Path(a.partition("=")[2]))) for a in pair]
        print(paired_table(cols[0], cols[1]))
        return
    args = [a for a in sys.argv[1:] if a != "--fit"]
    want_fit = "--fit" in sys.argv[1:]
    cols = []
    for a in args:
        label, _, folder = a.partition("=")
        cols.append((label, reports(Path(folder))))
    out = ["<!-- generated by scripts/scale_table.py -->", "",
           "均值（标准差）；只有一个种子的列没有标准差。各列的随机种子：" + "；".join(
               f"{label}: {', '.join(str(r['config']['seed']) for r in reps)}" for label, reps in cols) + "。", "",
           "| | " + " | ".join(label for label, _ in cols) + (" | 随智能体总数增长的幂次 |" if want_fit else " |"),
           "|---|" + "---|" * (len(cols) + (1 if want_fit else 0))]
    for name, fn, digits, fittable in MEASURES:
        row = f"| {name} | " + " | ".join(ms([fn(r) for r in reps], digits) for _, reps in cols) + " |"
        if want_fit:
            k = fit([statistics.fmean(r["agents"] for r in reps) for _, reps in cols],
                    [statistics.fmean(fn(r) for r in reps) for _, reps in cols]) if fittable else None
            row += f" {k[0]:.2f}（R² {k[1]:.2f}） |" if k else " |"
        out.append(row)
    print("\n".join(out))


if __name__ == "__main__":
    main()
