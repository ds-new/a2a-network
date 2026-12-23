"""What a model saw, what it decided and what came of it: training data for the next model.

One JSON line per time an agent's model was asked for decisions:

    {"id", "agent", "drive": "buy" | "sell", "phase", "t", "messages": [...],
     "decisions": [{"action", "target", "to"?, "args", "kept", "rewards": [["reaction", 0.4], ...], "reward"}],
     "calls", "fallback", "reward", "instead"?}

``messages`` is the conversation as the model had it (system, observation, skill calls and results, answer), so it
can be used for supervised fine-tuning as it is. ``kept`` says whether the decision passed the checks in code.
Rewards arrive later, when the market has answered, and are added to the decision they belong to:

    buy drive   accept   what the principal made of the item (0 ignored .. 1 bought or shared), less 0.4 for their time
                buy      the principal's rating of what arrived (0..1) plus the share of the price limit that was saved;
                         -1 sent back, -0.5 not delivered
                any      -0.2 if the checks in code turned the decision down
    sell drive  propose  +0.5 let in, +1 bought, -0.5 turned away as irrelevant or too dear, -1 as unwanted or unsafe,
                         0 if the principal just had no time

A decision without a reward line has not been answered (yet): treat it as missing, not as zero. What an agent
as a whole made of its week is in the simulation's report.

``instead`` is there when the model only looked on: what the rules decided about the same, which is what was done. Then no
decision of the model gets a reward, since none was carried out.
"""

from __future__ import annotations

import json
from collections import deque
from pathlib import Path
from typing import Any

from .. import clock

VETOED = -0.2


class Trajectories:
    """Records of many agents. Holds the last ``limit``; with ``path``, a record is written when it leaves."""

    def __init__(self, limit: int = 50_000, path: Path | None = None):
        self.limit, self.path = limit, path
        self.records: deque[dict] = deque()
        self._keys: deque[list[tuple]] = deque()                  # of each record: under which names its decisions wait
        self._waiting: dict[tuple, dict] = {}                     # (agent, action, target, to) -> the decision it is about
        self.written = self._n = 0

    def add(self, *, agent: str, drive: str, phase: str | None, messages: list[dict], decisions: list, kept: set[int],
            calls: int, fallback: bool, instead: list | None = None) -> dict:
        rows, now = [], set()
        for d in decisions:
            row: dict[str, Any] = {"action": d.action, "target": d.target, "args": {k: v for k, v in d.args.items() if k != "url"},
                                   "kept": id(d) in kept, "rewards": []}
            if d.args.get("to"):
                row["to"] = d.args["to"]
            if not row["kept"]:
                row["rewards"].append(["vetoed", VETOED])
            elif instead is None and (key := (agent, d.action, d.target, row.get("to"))) not in now:   # said twice, it is done once: the first counts
                now.add(key)
                self._waiting[key] = row
            rows.append(row)
        self._n += 1         # (a name of its own: ids are drawn in order, and a record must not shift the ids of everything after it)
        rec = {"id": f"{int(clock.now())}-{self._n}", "agent": agent, "drive": drive, "phase": phase, "t": clock.now(), "messages": messages,
               "decisions": rows, "calls": calls, "fallback": fallback}
        if instead is not None:
            rec["instead"] = [{"action": d.action, "target": d.target, "args": {k: v for k, v in d.args.items() if k != "url"}} for d in instead]
        self.records.append(rec)
        self._keys.append([(key, self._waiting[key]) for key in now])
        while len(self.records) > self.limit:
            for key, row in self._keys.popleft():      # (whatever comes now comes too late for this one)
                if self._waiting.get(key) is row:
                    del self._waiting[key]
            self._write([self.records.popleft()])
        return rec

    def outcome(self, agent: str, action: str, target: str, what: str, value: float, to: str | None = None) -> None:
        """The market has answered a decision. (Ignored if no model made it.)"""
        row = self._waiting.get((agent, action, target, to))
        if row is not None:
            row["rewards"].append([what, round(float(value), 4)])

    @staticmethod
    def _finished(rec: dict) -> dict:
        for row in rec["decisions"]:
            row["reward"] = round(sum(v for _, v in row["rewards"]), 4) if row["rewards"] else None
        got = [row["reward"] for row in rec["decisions"] if row["reward"] is not None]
        return {**rec, "reward": round(sum(got), 4) if got else None}

    def _write(self, recs: list[dict]) -> None:
        if self.path is None:
            return
        with open(self.path, "a", encoding="utf-8", errors="replace") as f:
            for r in recs:
                f.write(json.dumps(self._finished(r), ensure_ascii=False) + "\n")
        self.written += len(recs)

    def flush(self, path: Path | None = None) -> int:
        """Write everything that is still held. Returns how many records the file has got from here in all."""
        self.path = path or self.path
        self._write(list(self.records))
        self.records.clear()
        self._keys.clear()
        self._waiting.clear()
        return self.written


__all__ = ["Trajectories"]
