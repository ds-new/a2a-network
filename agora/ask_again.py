"""Ask the model itself what was asked of it before, and hold the two answers side by side.

Every experiment of v0.5 and v0.6 was run through a queue (``agora/sim/relay.py``): the agents' questions waited, and agents with a model behind
them brought the answers, which were written down. That record is what makes a run repeatable without a key. What it cannot show is whether the
same model, asked the same question over the API, answers the same way. This asks it:

    python -m agora.ask_again runs/v0.6/final/words                      # what it would cost, and nothing else
    ANTHROPIC_API_KEY=... python -m agora.ask_again runs/v0.6/final/words --yes

The key is read from the environment and from nowhere else; without ``--yes`` nothing is sent. What comes back is written in the same format as
the record (one JSON object per line), so a run can be repeated from it, word for word, by anybody:

    python scripts/live_runs.py words out/words-again --answers out/words-again/answers.jsonl

The comparison is of what follows from an answer, not of its words: for each question, which offers it called "fits" and which "open" (reading),
or which line and choices it would have made (making). Where the two differ, both are printed.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from collections import Counter
from pathlib import Path

from .llm import CLAUDE, LLMClient, LLMUnavailable, extract_json, llm_config, tidy_key
from .mind.reading import MAKE_SCHEMA, SCHEMA, _making, _reading
from .sim.claude_api import Ask
from .sim.relay import key_of

# What a question of this kind asks for, and how to read an answer to it. The record keeps the system prompt and what was asked, not the
# format that went with it: it is found by the key, which is over all three.
KINDS = {"read": (SCHEMA, _reading), "make": (MAKE_SCHEMA, _making), "none": (None, None)}
PRICE = {"in": 15.0, "out": 75.0}      # US dollars per million tokens, Opus 5.6 (platform.claude.com/docs/en/about-claude/pricing, Oct 2026)
PER_TOKEN = 3.6                        # characters: what a token comes to in these questions (measured on v0.6's record)


def read_record(path: Path) -> tuple[dict[str, str], list[dict]]:
    """(system prompt by name, the answers that were given). Lines that are not whole are left out: a file may have been killed while it was written."""
    prompts, answers = {}, []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "system" in rec and "key" in rec:        # (both have a "prompt": a name)
            answers.append(rec)
        elif "system" in rec:
            prompts[rec["prompt"]] = rec["system"]
        elif "key" in rec:
            answers.append(rec)
    return prompts, answers


def questions(path: Path, model: str) -> list[dict]:
    """Every question of a record that can be put again: the one that was put, down to the format, which is found by the key it was filed under.

    A question that goes on from another (the model was asked to answer again, in the same conversation) is left out: what it answers depends on
    what it said before, and that was not written down in full."""
    prompts, answers = read_record(path)
    out, left = [], Counter()
    for a in answers:
        system, asked = prompts.get(a.get("prompt"), ""), a.get("asked") or []
        if not system or not isinstance(asked, list) or len(asked) != 1 or (asked[0].get("role") != "user"):
            left["goes on from another question"] += 1
            continue
        kind = next((k for k, (schema, _) in KINDS.items()
                     if key_of(Ask(model, system, asked, schema, None, 0)) == a["key"]), None)
        if kind is None:
            left["no format of this version makes its key"] += 1
            continue
        out.append({"key": a["key"], "kind": kind, "system": system, "asked": asked, "was": a.get("text", ""), "by": str(a.get("model") or ""),
                    "chars": a.get("chars") or [len(system), len(asked[0]["content"]), len(a.get("text", ""))]})
    for why, n in left.items():
        print(f"  left out: {n} ({why})", file=sys.stderr)
    return out


def what_it_says(kind: str, text: str) -> dict | None:
    """What follows from an answer, whatever words it is in: for reading, which offers each request was said to fit; for making, the line and
    the choices. None: it is no answer to that question."""
    _, form = KINDS[kind]
    try:
        said = form(extract_json(text)) if form is not None else None
    except (ValueError, AttributeError):
        return None
    if said is None:
        return None
    if kind == "read":
        return {r["id"]: {"fits": sorted(r["fits"]), "open": sorted(r["open"]), "steers": sorted(said["steers"])} for r in said["requests"]}
    return {r["id"]: {"line": r["line"], "choose": sorted(r["choose"])} for r in said["requests"]}


def cost(qs: list[dict]) -> tuple[float, int, int, float]:
    """What it would cost to ask them all once, by the price list and by how long the questions and the answers were, and what it could come to at
    most. Two things the lengths of the record cannot tell (the fifteenth verification):

    * the system prompt is the same in every question of a kind and is cached after the first, which this does not count: that makes the figure too high,
      by at most the caching discount on the prompt;
    * a model that thinks before it answers is billed for the thinking, and no recorded answer holds any of it (only the text blocks were kept). At
      ``max_tokens`` and the price of output that is far more than the answers themselves, so the figure can be much too low. The second number is that
      bound: every answer as long as the model is allowed to make it."""
    in_chars = sum(c[0] + c[1] for q in qs for c in [q["chars"]])
    out_chars = sum(q["chars"][2] for q in qs)
    dollars = (in_chars / PER_TOKEN * PRICE["in"] + out_chars / PER_TOKEN * PRICE["out"]) / 1e6
    most = (in_chars / PER_TOKEN * PRICE["in"] + len(qs) * CLAUDE["max_tokens"] * PRICE["out"]) / 1e6
    return dollars, in_chars, out_chars, most


async def ask_them(qs: list[dict], out: Path, cfg: dict, at_once: int, timeout: float) -> list[dict]:
    """Put each question once, write every answer down as it comes (so that this can be stopped and gone on with), and return what was said."""
    client, done, said = LLMClient(cfg, timeout=timeout), {}, []
    if out.exists():
        for rec in read_record(out)[1]:
            done[rec["key"]] = rec.get("text", "")
    left = [q for q in qs if q["key"] not in done]
    print(f"{len(qs) - len(left)} of {len(qs)} are answered already in {out}; asking {len(left)}", file=sys.stderr)
    names, gate = {}, asyncio.Semaphore(at_once)
    with out.open("a", encoding="utf-8") as f:
        async def one(q: dict) -> None:
            async with gate:
                schema, _ = KINDS[q["kind"]]
                try:
                    text = await client.chat([{"role": "system", "content": q["system"]}, *q["asked"]], schema=schema, timeout=timeout)
                except LLMUnavailable as exc:
                    said.append({**q, "now": None, "why": str(exc)})
                    print(f"  no answer to {q['key'][:8]}: {exc}", file=sys.stderr)
                    return
                if q["system"] not in names:      # (as the record has it: the prompt once, then every answer under its name)
                    names[q["system"]] = name = "S-" + q["key"][:4]
                    f.write(json.dumps({"prompt": name, "system": q["system"]}, ensure_ascii=False) + "\n")
                f.write(json.dumps({"key": q["key"], "by": "api", "model": cfg["model"], "seconds": None,
                                    "chars": [len(q["system"]), len(q["asked"][0]["content"]), len(text)],
                                    "prompt": names[q["system"]], "asked": q["asked"], "text": text}, ensure_ascii=False) + "\n")
                f.flush()
                said.append({**q, "now": text})
        await asyncio.gather(*(one(q) for q in left))
    await client.aclose()
    for q in qs:                                 # what was answered before this run, from the file
        if q["key"] in done:
            said.append({**q, "now": done[q["key"]]})
    print(json.dumps(client.summary(), ensure_ascii=False), file=sys.stderr)
    return said


def compare(said: list[dict]) -> dict:
    """Question by question: does what follows from the new answer agree with what was recorded?"""
    out = {"asked": len(said), "same": 0, "differ": 0, "no_answer": 0, "unreadable": 0, "differences": []}
    for q in sorted(said, key=lambda x: x["key"]):
        if q.get("now") is None:
            out["no_answer"] += 1
            continue
        then, now = what_it_says(q["kind"], q["was"]), what_it_says(q["kind"], q["now"])
        if now is None or then is None:
            out["unreadable"] += 1
            continue
        if then == now:
            out["same"] += 1
        else:
            out["differ"] += 1
            out["differences"].append({"key": q["key"], "kind": q["kind"], "asks": q["asked"][0]["content"][:400],
                                       "then": then, "now": now})
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agora-ask-again", description="Put the recorded questions of a run to the model itself, over the API.")
    ap.add_argument("run", type=Path, help="a directory with answers.jsonl, or the file itself (runs/v0.6/final/words)")
    ap.add_argument("--out", type=Path, help="where the new answers go (default: RUN/again/answers.jsonl)")
    ap.add_argument("--yes", action="store_true", help="send the questions (without this, only what it would cost is printed)")
    ap.add_argument("--model", help="which model to ask (default: the one the record says answered before)")
    ap.add_argument("--base-url", default=CLAUDE["base_url"])
    ap.add_argument("--effort", default=CLAUDE["effort"])
    ap.add_argument("--at-once", type=int, default=4)
    ap.add_argument("--timeout", type=float, default=CLAUDE["timeout_s"])
    ap.add_argument("--most", type=int, help="ask at most this many of them (the first, by their key)")
    ap.add_argument("--key-env", default="ANTHROPIC_API_KEY", help="the environment variable that holds the key (never the key itself)")
    args = ap.parse_args(argv)

    record = args.run if args.run.is_file() else args.run / "answers.jsonl"
    if not record.is_file():
        ap.error(f"no record of answers at {record}")
    qs = questions(record, args.model or CLAUDE["model"])
    if not qs:
        ap.error(f"{record} holds no question that can be put again by itself")
    if not args.model:         # the same model that answered before, so that the two answers can be held side by side
        args.model = Counter(q["by"] for q in qs if q["by"]).most_common(1)[0][0] if any(q["by"] for q in qs) else CLAUDE["model"]
    qs = sorted(qs, key=lambda q: q["key"])[: args.most]
    dollars, in_chars, out_chars, most = cost(qs)
    kinds = Counter(q["kind"] for q in qs)
    print(f"{len(qs)} questions ({', '.join(f'{n} {k}' for k, n in sorted(kinds.items()))}) from {record}")
    print(f"about {in_chars / PER_TOKEN / 1000:.0f}k tokens in and {out_chars / PER_TOKEN / 1000:.0f}k out: "
          f"some ${dollars:.2f} at {PRICE['in']:.0f}/{PRICE['out']:.0f} per million ({args.model}, and the price may have changed)")
    print(f"the answers of the record carry no thinking, which is billed as output: with every answer as long as it is allowed to be "
          f"({CLAUDE['max_tokens']} tokens) it would be ${most:.2f}. What it comes to lies between the two, nearer the first where the model thinks little.")
    if not args.yes:
        print("Nothing was sent. Run it again with --yes to ask, and set the key in " + args.key_env + ".")
        return 0
    key = os.environ.get(args.key_env, "")
    if not key:
        ap.error(f"there is no key in {args.key_env}. The key belongs in the environment, not in a command line (it is kept in the shell's history)")
    try:
        tidy_key(key)
    except ValueError as exc:
        ap.error(f"what is in {args.key_env} cannot be a key: {exc}")
    out = args.out or (args.run if args.run.is_dir() else args.run.parent) / "again" / "answers.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    cfg = {**(llm_config() or {}), "provider": "anthropic", "base_url": args.base_url.rstrip("/"), "model": args.model,
           "effort": args.effort, "json": "schema", "api_key": key, "concurrency": args.at_once}
    said = asyncio.run(ask_them(qs, out, cfg, args.at_once, args.timeout))
    how = compare(said)
    (out.parent / "compared.json").write_text(json.dumps(how, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nthe same: {how['same']}, different: {how['differ']}, no answer: {how['no_answer']}, could not be read: {how['unreadable']}")
    for d in how["differences"][:20]:
        print(f"\n--- {d['key'][:8]} ({d['kind']})\n    asked: {d['asks'][:200]}\n    then:  {json.dumps(d['then'], ensure_ascii=False)[:300]}\n    now:   {json.dumps(d['now'], ensure_ascii=False)[:300]}")
    print(f"\nanswers: {out}\ncompared: {out.parent / 'compared.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
