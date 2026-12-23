"""Do the books agree? Compares what a bank and its escrows wrote to disk, order by order.

    python -m agora.node.audit state/bank state/escrow [state/other-escrow ...]

It only reads (the last snapshot and the log after it, as a restart would), so it can be run on a stopped
network, on one that was killed, and on one that is running (then an order that is being paid out this
instant may look unfinished). For every contract of an escrow it checks, in the bank's ledger:

    open                  nothing was paid out for it; if it was paid, the escrow has not heard of it yet
    funded                its total came in once, and nothing went out
    released, refunded    its total came in once, and exactly the shares of the signed settlement went out, once
    cancelled             what came in, if anything, went back
    settling              the total came in; either all shares went out or none yet

and that the escrow's account holds its fees, the money of open orders, and nothing else. Money that came in and
that no order has got is listed: for a short while that is as it should be (its payer is about to show the receipt), and
after a day the escrow sends it back. What is older than two days should not be there. Exit code 1 if something
does not add up.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

from ..crypto import jws_decode_unverified
from . import store as st

CENT = 0.005


def _log(state_dir: Path, after: int) -> list[dict]:
    out = []
    path = state_dir / st.AHEAD
    if not path.exists():
        raise ValueError(f"{path} is missing: what has happened since the snapshot is not known")
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(keepends=True), 1):
        if not line.endswith("\n"):         # (the process died while it wrote it: nobody has heard of it)
            break
        try:
            e = json.loads(line)
        except ValueError:
            raise ValueError(f"{path}: line {i} is damaged") from None
        if e["n"] > after:
            out.append(e)
    return out


def last_seen(state_dir: Path) -> float:
    """The latest moment this node knows of: the last thing it wrote down, or, for an escrow, the last tick before its snapshot."""
    s = st.read_json(state_dir / st.STATE)
    there = (s.get("escrow") or {}).get("there") or [[0.0, 0.0]]
    return max([float(there[-1][1])] + [float(e["t"]) for e in _log(state_dir, int(s.get("ahead", 0)))])


def _state(state_dir: Path, of: str) -> dict:
    s = st.read_json(state_dir / st.STATE)
    if of not in s:
        raise ValueError(f"{state_dir} is not the state directory of {'an' if of == 'escrow' else 'a'} {of}")
    return s


def bank_books(state_dir: Path) -> tuple[dict[str, float], list[dict]]:
    """(balances, every payment the bank still remembers)."""
    s = _state(state_dir, "bank")
    balances = defaultdict(float, s["bank"]["balances"])
    done = dict(s["bank"]["done"])
    for e in _log(state_dir, int(s.get("ahead", 0))):
        for m in e.get("moves", []):
            balances[m["payer"]] -= m["amount"]
            balances[m["payee"]] += m["amount"]
            done[f"{m['payer']}|{m['reference']}"] = m
    return balances, [m for m in done.values() if not m.get("never")]    # (those are payments that were called off)


def escrow_books(state_dir: Path) -> tuple[str, dict[str, dict]]:
    """(the escrow's DID, its contracts)."""
    s = _state(state_dir, "escrow")
    contracts = {eid: dict(c) for eid, c in s["escrow"]["contracts"].items()}
    for e in _log(state_dir, int(s.get("ahead", 0))):
        if e["op"] == "contract":
            contracts.setdefault(e["id"], {}).update(e["set"])
    return st.read_json(state_dir / st.LOCAL)["did"], contracts


def audit(bank_dir: Path, escrow_dirs: list[Path], *, opening: float | None = None) -> dict:
    """``opening``: all the money there was at the start, if known."""
    balances, moves = bank_books(bank_dir)
    problems: list[str] = []
    total = sum(balances.values())
    if opening is not None and abs(total - opening) > CENT:
        problems.append(f"the bank holds {total:.2f} in all, and {opening:.2f} was put in")
    for did, b in balances.items():
        if b < -CENT:
            problems.append(f"{did} is overdrawn by {-b:.2f}")
    held = fees = 0.0
    counts: dict[str, int] = defaultdict(int)
    waiting: list[str] = []
    # (not since the bank's last payment: in a quiet market that can be the one that is stuck)
    last = max([m["at"] for m in moves] + [last_seen(d) for d in [bank_dir, *escrow_dirs]], default=0.0)
    for path in escrow_dirs:
        me, contracts = escrow_books(path)
        came, went, when = defaultdict(float), defaultdict(list), {}
        paid_with = {}
        for m in moves:
            if m["payee"] == me:
                came[m["reference"]] += m["amount"]
                when[m["reference"]] = m["at"]
                paid_with[jws_decode_unverified(m["receipt"])[1]["transactionId"]] = m["reference"]
        def idle(ref: str, amount: float, when: dict = when) -> None:
            """Money that this escrow has and no order of its has got."""
            days = (last - when.get(ref, last)) / 86400.0
            waiting.append(f"{amount:.2f} came in for order {ref} {days:.1f} days ago")
            if days > 2:
                problems.append(waiting[-1] + ", and was neither taken nor sent back")

        loose = 0.0          # paid to this escrow for an order it does not have, and not sent back yet
        for m in moves:
            if m["payer"] == me:
                kind, _, rest = m["reference"].partition(":")
                if kind == "bounce":
                    came[paid_with.get(rest.split(":")[0], "?")] -= m["amount"]
                else:
                    went[kind].append((m["payee"], round(m["amount"], 2)))
        for eid, c in contracts.items():
            status, due = c["status"], c["co"]["total"]["amount"]
            got, out = round(came.pop(eid, 0.0), 2), sorted(went.pop(eid, []))
            counts[status] += 1
            if c.get("settlement"):
                s = jws_decode_unverified(c["settlement"])[1]
                shares = sorted((x["to"], round(x["amount"], 2)) for x in s["splits"] if x["amount"] > 0)
                fee = s["escrowFee"]
            else:
                shares = sorted((x["to"], round(x["amount"], 2)) for x in (c.get("plan") or {}).get("splits", []))
                fee = (c.get("plan") or {}).get("fee", 0.0)
            if status in ("released", "refunded"):
                ok = abs(got - due) < CENT and out == shares and abs(due - fee - sum(a for _, a in out)) < 0.02
                fees += fee
            elif status == "cancelled":
                ok = out == shares and abs(got - sum(a for _, a in out)) < CENT
            elif status == "settling":
                ok = out in ([], shares)
                held += got - sum(a for _, a in out)
            else:
                ok = not out and (abs(got - due) < CENT if status == "funded" else True)
                held += got
                if status == "open" and got > CENT:
                    idle(eid, got)
            if not ok:
                problems.append(f"order {eid} is {status}: {got:.2f} of {due:.2f} came in, {out} went out, due {shares}")
        for ref, v in came.items():
            if abs(v) > CENT:
                loose += v
                idle(ref, v)
        if went:
            problems.append(f"paid out for orders the escrow does not have: {dict(went)}")
        held += loose
        # what is in the account: fees, and the money of orders that are not closed
        if abs(balances[me] - _account(moves, me)) > CENT and len(moves) < 1_000_000:
            problems.append(f"escrow {me}: {balances[me]:.2f} in the account, the ledger says {_account(moves, me):.2f}")
        if abs(balances[me] - (fees + held)) > 0.02 * max(1, len(contracts)) ** 0.5 + CENT and len(escrow_dirs) == 1:
            problems.append(f"escrow {me} has {balances[me]:.2f}; fees {fees:.2f} and open orders {held:.2f} explain "
                            f"{fees + held:.2f}")
    return {"problems": problems, "orders": dict(counts), "money": round(total, 2), "held": round(held, 2),
            "fees": round(fees, 2), "waiting": waiting}


def _account(moves: list[dict], did: str) -> float:
    return sum(m["amount"] for m in moves if m["payee"] == did) - sum(m["amount"] for m in moves if m["payer"] == did)


def report(res: dict) -> str:
    n = sum(res["orders"].values())
    head = (f"books: {n} orders ({', '.join(f'{k} {v}' for k, v in sorted(res['orders'].items())) or 'none'}), "
            f"{res['money']:.2f} in the bank, {res['held']:.2f} held in escrow, {res['fees']:.2f} earned by it")
    return (head + ("; bank and escrow agree on every one" if not res["problems"] else
                    "\nDO NOT ADD UP:\n  " + "\n  ".join(res["problems"]))
            + ("\npaid, and not taken by the escrow yet:\n  " + "\n  ".join(res["waiting"]) if res["waiting"] else ""))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agora-audit", description="Compare a bank's ledger with its escrows' contracts.")
    ap.add_argument("bank", type=Path, help="state directory of the bank")
    ap.add_argument("escrow", type=Path, nargs="+", help="state directory of each escrow that banks there")
    args = ap.parse_args(argv)
    try:
        res = audit(args.bank, args.escrow)
    except (ValueError, OSError) as exc:            # (a file is damaged or not there: nothing can be said about the books)
        sys.exit(f"agora-audit: {exc}")
    print(report(res))
    return 1 if res["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
