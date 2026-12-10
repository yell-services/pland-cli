import importlib.util
import json
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SCRIPT = _ROOT / "scripts" / "agent_usage_report.py"
_spec = importlib.util.spec_from_file_location("agent_usage_report", _SCRIPT)
assert _spec and _spec.loader
report = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(report)

_FIXTURES = _ROOT / "tests" / "fixtures" / "transcripts"
_FILES = [_FIXTURES / "claude.jsonl", _FIXTURES / "codex.jsonl"]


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


def test_no_free_text_in_output():
    assert "Secret Name" in (_FIXTURES / "claude.jsonl").read_text()
    assert "Secret Name" not in json.dumps(report.analyze(_FILES))


def test_raw_http_without_cli_use_is_not_a_bypass(tmp_path):
    rows = (
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "t1", "input": {
            "command": "curl -s https://cloud-api.pland.app/v2/users"}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "t1",
                                                  "content": "[]"}]}},
    )
    session = tmp_path / "curl_only.jsonl"
    session.write_text("".join(json.dumps(r) + "\n" for r in rows))
    result = report.analyze([session])
    assert (result["sessions"], result["bypass"]) == (0, 0)


def test_sessions_in_this_repo_are_skipped(tmp_path):
    own = tmp_path / "own.jsonl"
    own.write_text(json.dumps({"type": "user", "cwd": str(_ROOT / "src")}) + "\n")
    assert report.in_repo(own)
    assert not report.in_repo(_FIXTURES / "claude.jsonl")
    assert not report.in_repo(_FIXTURES / "codex.jsonl")
