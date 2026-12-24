"""The command that puts the recorded questions of a run to the model itself (``python -m agora.ask_again``).

Tried here against the stand-in service of this repository, over a real socket and with the real client: what it sends, what it writes down,
what it makes of an answer that differs from the one that was recorded, and that it goes on where it was stopped.
"""

import json
import threading
from pathlib import Path

import pytest
import uvicorn

from agora import ask_again
from agora.sim.claude_api import MessagesAPI

PORT = 8787
READ = ("You read for the agent of a person who is looking for something. You get what they ask for, in their own words, and offers of sellers. "
        "For each request, say which of the offers are what it asks for.")
ASKED = '{"requests": [{"id": "n1", "asks": "a pan: for an induction hob, at least 26 cm", "category": "cookware"}], "offers": [{"id": "i1", "title": "a 24 cm pan"}]}'


def record(tmp_path: Path, answers: list[str]) -> Path:
    """A record as the queue writes it: the system prompt once, then one answer per question."""
    out, lines = tmp_path / "answers.jsonl", [json.dumps({"prompt": "S-test", "system": READ})]
    for i, text in enumerate(answers):
        asked = [{"role": "user", "content": ASKED.replace("n1", f"n{i + 1}")}]
        key = ask_again.key_of(ask_again.Ask("claude-opus-5-6", READ, asked, ask_again.SCHEMA, None, 0))
        lines.append(json.dumps({"key": key, "by": f"o{i}", "model": "claude-opus-5-6", "seconds": 1.0,
                                 "chars": [len(READ), len(asked[0]["content"]), len(text)], "prompt": "S-test",
                                 "asked": asked, "text": text}))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def says(fits: list[str], ident: str = "n1") -> str:
    return json.dumps({"requests": [{"id": ident, "why": "because", "fits": fits, "open": []}], "steers": []})


@pytest.fixture
def service():
    """The stand-in for the Messages API, on a port of its own."""
    api = MessagesAPI(lambda ask: says(["i1"], json.loads(ask.messages[-1]["content"])["requests"][0]["id"]))
    server = uvicorn.Server(uvicorn.Config(api.app, host="127.0.0.1", port=PORT, log_level="error"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        pass
    yield api
    server.should_exit = True
    thread.join(timeout=10)


def ran(args: list[str]) -> int:
    """The command, in a thread of its own (it has an event loop of its own)."""
    out = []
    t = threading.Thread(target=lambda: out.append(ask_again.main(args)))
    t.start()
    t.join(timeout=120)
    assert out, "the command did not finish"
    return out[0]


def test_it_says_what_it_would_cost_and_sends_nothing_without_being_told_to(tmp_path, capsys, monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    path = record(tmp_path, [says(["i1"]), says([])])
    assert ran([str(path)]) == 0
    said = capsys.readouterr().out
    assert "2 questions (2 read)" in said and "Nothing was sent" in said and "$" in said
    assert not (tmp_path / "again").exists()
    # with --yes and no key in the environment it stops, and says where the key belongs
    with pytest.raises(SystemExit):
        ask_again.main([str(path), "--yes"])
    assert "ANTHROPIC_API_KEY" in capsys.readouterr().err


def test_it_asks_again_writes_the_answers_down_and_says_which_differ(tmp_path, capsys, monkeypatch, service):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-test-0123456789")
    path = record(tmp_path, [says(["i1"]), says([]), "this is no answer at all"])
    assert ran([str(path), "--yes", "--base-url", f"http://127.0.0.1:{PORT}", "--at-once", "2"]) == 0
    said = capsys.readouterr().out
    out = tmp_path / "again" / "answers.jsonl"
    assert len(service.asked) == 3 and [a.model for a in service.asked] == ["claude-opus-5-6"] * 3
    assert all(a.schema == ask_again.SCHEMA and a.system == READ for a in service.asked)
    rows = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    assert len([r for r in rows if "key" in r]) == 3 and len([r for r in rows if "system" in r and "key" not in r]) == 1
    how = json.loads((tmp_path / "again" / "compared.json").read_text(encoding="utf-8"))
    # the service says "fits i1" to all three: one agrees with what was recorded, one differs, and one record is no answer
    assert (how["asked"], how["same"], how["differ"], how["unreadable"], how["no_answer"]) == (3, 1, 1, 1, 0)
    assert how["differences"][0]["then"] != how["differences"][0]["now"] and "the same: 1, different: 1" in said
    # stopped and gone on with: what is answered already is not asked again
    assert ran([str(path), "--yes", "--base-url", f"http://127.0.0.1:{PORT}"]) == 0
    assert len(service.asked) == 3 and "3 of 3 are answered already" in capsys.readouterr().err


def test_a_question_that_goes_on_from_another_is_left_out(tmp_path, capsys):
    path = record(tmp_path, [says(["i1"])])
    rows = path.read_text(encoding="utf-8").splitlines()
    one = json.loads(rows[1])
    rows.append(json.dumps({**one, "key": "x" * 32, "asked": [*one["asked"], {"role": "assistant", "content": "{}"}, {"role": "user", "content": "again"}]}))
    rows.append(json.dumps({**one, "key": "y" * 32}))            # a key that no format of this version makes
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")
    assert ran([str(path)]) == 0
    assert "1 questions (1 read)" in capsys.readouterr().out
