import importlib.util
import json
import os
from datetime import datetime
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SCRIPT = _ROOT / "scripts" / "agent_usage_report.py"
_spec = importlib.util.spec_from_file_location("agent_usage_report", _SCRIPT)
assert _spec and _spec.loader
report = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(report)

_FIXTURES = _ROOT / "tests" / "fixtures" / "transcripts"
_FILES = [_FIXTURES / "claude.jsonl", _FIXTURES / "codex.jsonl"]
_TRACEBACK = 'Exit code 1\nTraceback (most recent call last):\n  File "<string>", line 1\n'


def _session(path, command="pland users list", out="[]", err=False, cwd="/home/dev/shop",
             ts=None):
    """A one-call Claude Code transcript."""
    stamp = {"timestamp": ts} if ts else {}
    rows = (
        {"type": "assistant", "cwd": cwd, **stamp, "message": {"content": [
            {"type": "tool_use", "id": "t1", "input": {"command": command}}]}},
        {"type": "user", "cwd": cwd, **stamp, "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t1", "content": out, "is_error": err}]}},
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    return path


def _sessions_counted(tmp_path, capsys, files, *flags):
    listing = tmp_path / "list.txt"
    listing.write_text("".join(f"{f}\n" for f in files))
    assert report.main(["--list", str(listing), *flags]) == 0
    return json.loads(capsys.readouterr().out)["sessions"]


def test_counts_on_synthetic_transcripts():
    assert report.analyze(_FILES) == {
        "sessions": 2,
        "calls": 6,
        "lookups": 1,
        "use": 5,
        "failed": 3,
        "failed_in_agent_scripts": 1,
        "piped": 1,
        "output_chars": {"median": 44, "p90": 109, "max": 109},
        "bypass": 1,
        "error_categories": {"unknown-option": 1, "traceback-KeyError": 1, "http-404": 1},
    }


def test_no_free_text_in_output(tmp_path):
    data_line = _session(tmp_path / "a.jsonl", out=_TRACEBACK + "KeyError: 'x'\nMüllerGmbHWarning",
                         err=True)
    custom = _session(tmp_path / "b.jsonl", out=_TRACEBACK + "AlexExampleSalaryError: boom",
                      err=True)
    assert "Secret Name" in (_FIXTURES / "claude.jsonl").read_text()
    result = report.analyze([*_FILES, data_line, custom])
    dumped = json.dumps(result, ensure_ascii=False)
    for text in ("Secret Name", "MüllerGmbH", "AlexExample"):
        assert text not in dumped
    assert result["error_categories"]["traceback-KeyError"] == 2
    assert result["error_categories"]["traceback-other"] == 1


def test_raw_http_without_cli_use_is_not_a_bypass(tmp_path):
    session = _session(tmp_path / "curl_only.jsonl",
                       command="curl -s https://cloud-api.pland.app/v2/users")
    result = report.analyze([session])
    assert (result["sessions"], result["bypass"]) == (0, 0)


def test_since_filters_by_session_start(tmp_path, capsys):
    before = _session(tmp_path / "before.jsonl", ts="2026-11-30T12:00:00Z")
    after = _session(tmp_path / "after.jsonl", ts="2026-11-30T23:30:00Z")  # 00:30 in Berlin
    untimed = _session(tmp_path / "untimed.jsonl")
    old = datetime(2026, 11, 15).timestamp()
    os.utime(untimed, (old, old))  # no timestamps: the file's mtime decides
    files = [before, after, untimed]
    assert _sessions_counted(tmp_path, capsys, files) == 3
    assert _sessions_counted(tmp_path, capsys, files, "--since", "2026-12-01") == 1


def test_list_applies_the_repo_filter(tmp_path, capsys):
    own = _session(tmp_path / "own.jsonl", cwd=str(_ROOT / "src"))
    other = _session(tmp_path / "other.jsonl")
    assert _sessions_counted(tmp_path, capsys, [own, other]) == 1


def test_subagents_are_skipped_by_default(tmp_path, capsys):
    sub = _session(tmp_path / "proj" / "s1" / "subagents" / "agent-1.jsonl")
    main = _session(tmp_path / "proj" / "s1.jsonl")
    assert _sessions_counted(tmp_path, capsys, [sub, main]) == 1
    assert _sessions_counted(tmp_path, capsys, [sub, main], "--include-subagents") == 2
