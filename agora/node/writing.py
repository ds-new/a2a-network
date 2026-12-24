"""What there is to read, made to order (v0.7).

Goods are made to order by naming the choices: a jacket, size L, with a hood. A text has to be written. A node can have it in two ways, which its owner
names in the ``[[sell.line]]``:

    parts     a file for every choice. The text is the files of the choices that were made, one after the other: a guide put together from what its author has
              written about each city, each season, and each kind of traveller
    program   a program of the owner's own. It is told which choices were made (one JSON object on its standard input) and writes the text to its standard
              output: a cut of a table, a report from a database, or whatever a model of its own writes

What somebody asked for, in their own words, is not passed on to the program: these words are a stranger's, and what they come to is in the choices. (They are
in the choices as the owner has put them, so nothing that a stranger writes ever reaches it.)
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import os
import signal
from pathlib import Path

log = logging.getLogger("agora.node")
LONGEST = 60_000             # characters of a text
PASSED_ON = ("PATH", "HOME", "USER", "LANG", "LC_ALL", "LC_CTYPE", "TZ", "TMPDIR", "SYSTEMROOT", "PYTHONIOENCODING")       # of this node's environment: no keys


class CannotWrite(RuntimeError):
    """There is no text, and why."""


def fit(text: str, what: str) -> str:
    text = text.strip()
    if not text:
        raise CannotWrite(f"{what} is empty")
    if len(text) > LONGEST:
        raise CannotWrite(f"{what} is longer than {LONGEST} characters")
    return text


def from_parts(files: list[Path | None]) -> str:
    """The files one after the other, read now: whoever keeps them up to date sells what is up to date."""
    out = []
    for f in files:
        if f is not None:
            try:
                out.append(f.read_text(encoding="utf-8").strip())
            except (OSError, UnicodeError) as exc:
                raise CannotWrite(f"{f.name} cannot be read ({type(exc).__name__})") from exc
    return fit("\n\n".join(x for x in out if x), "the text put together from parts")


async def by_program(command: list[str], told: dict, *, cwd: Path, seconds: float, env: dict[str, str]) -> str:
    """What the program writes. It is stopped, with everything it has started, if it takes too long or writes too much."""
    name = Path(command[0]).name
    try:
        proc = await asyncio.create_subprocess_exec(*command, cwd=str(cwd), env=env, start_new_session=True, stdin=asyncio.subprocess.PIPE,
                                                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    except OSError as exc:
        raise CannotWrite(f"{name} could not be started ({exc.strerror or type(exc).__name__})") from exc
    most = 4 * LONGEST + 4             # (a character is at most four bytes)

    async def read_all(stream, limit: int) -> bytes:
        got = bytearray()
        while chunk := await stream.read(65_536):
            got += chunk
            if len(got) > limit:
                raise CannotWrite(f"{name} writes more than {LONGEST} characters")
        return bytes(got)

    async def tail(stream) -> bytes:
        got = b""
        while chunk := await stream.read(65_536):
            got = (got + chunk)[-400:]
        return got

    async def hand_over() -> None:
        with contextlib.suppress(ConnectionError):          # (a program need not read what it is told)
            proc.stdin.write(json.dumps(told, ensure_ascii=False).encode() + b"\n")
            await proc.stdin.drain()
            proc.stdin.close()
    try:
        async with asyncio.timeout(seconds):
            _, out, err = await asyncio.gather(hand_over(), read_all(proc.stdout, most), tail(proc.stderr))
            code = await proc.wait()
    except TimeoutError:
        raise CannotWrite(f"{name} was not done after {seconds:g} s") from None
    finally:
        if proc.returncode is None:
            with contextlib.suppress(ProcessLookupError, PermissionError):
                os.killpg(proc.pid, signal.SIGKILL)
            with contextlib.suppress(Exception):
                await proc.wait()
    if code != 0:
        raise CannotWrite(f"{name} ended with code {code}: {err.decode('utf-8', 'replace').strip()[-300:]}")
    try:
        return fit(out.decode("utf-8"), f"what {name} wrote")
    except UnicodeError:
        raise CannotWrite(f"{name} does not write UTF-8") from None


def environment(names: list[str]) -> dict[str, str]:
    """What the program finds in its environment: the usual, and what the owner has named. Not the key of this node's model, unless it is named."""
    return {k: os.environ[k] for k in (*PASSED_ON, *names) if k in os.environ}


async def write(line, choice: list[int], base_dir: Path) -> str | None:
    """The text for these choices of a ``[[sell.line]]`` (config.LineTemplate). None if there is none: the owner finds in the log why."""
    try:
        if line.parts:
            return from_parts([line.parts[g][c] for g, c in enumerate(choice)])
        told = {"category": line.category, "makes": line.makes, "choices": [line.choices[g][c] for g, c in enumerate(choice)], "picked": list(choice)}
        return await by_program(line.program, told, cwd=base_dir, seconds=line.seconds, env=environment(line.env))
    except CannotWrite as exc:
        log.warning("nothing was made for a request in %s: %s", line.category, exc)
        return None


__all__ = ["CannotWrite", "LONGEST", "write"]
