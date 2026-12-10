"""Measure how coding agents use the pland CLI, from local Claude Code and Codex transcripts.

    uv run python -I scripts/agent_usage_report.py             # ~/.claude, ~/.codex sessions
    uv run python -I scripts/agent_usage_report.py --list FILE # transcript paths, one per line

Prints aggregates only: counts, output sizes and error categories. Transcripts hold
account data (names, salaries, API responses), so no command, output or error text
ever reaches the report; error lines are reduced to a fixed set of categories. The
scan skips sessions whose working directory is inside this repo.
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

# A pland invocation in a shell command; only the first one per command counts.
_PLAND = re.compile(r"(?:^|[\s;&|(])(?:uvx --from \S+ |\.venv/bin/|uv run )?pland(\s[^|;&\n]*)")
_BYPASS = re.compile(r"cloud-api\.pland\.app|beta-api\.pland\.app")
_PIPED = re.compile(r"pland[^\n]*\|\s*(jq|python|head|tail|grep|wc)")
_ERROR = re.compile(
    r"Error:|error:|Traceback|No such command|No such option|Missing (argument|option)"
    r"|HTTP \d{3}|\"status\":\s*[45]\d\d|PlandError|Got unexpected extra|Invalid value"
)
_LOOKUPS = {"describe", "schema", "find"}
_EXIT = re.compile(r"Process exited with code (\d+)")
_RESULT_ID = re.compile(rb'"(?:tool_use_id|call_id)"\s*:\s*"([^"]+)"')
_CWD = re.compile(rb'"cwd"\s*:\s*"([^"]*)"')
_STATUS = re.compile(r"HTTP (\d{3})\b|\"status\":\s*([1-5]\d\d)\b")
_EXCEPTION = re.compile(
    r"^(?:[A-Za-z_]\w*\.)*([A-Z]\w*(?:Error|Exception|Interrupt|Exit|Iteration|Warning))(?::|$)",
    re.M,
)


def _text(content: object) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(_text(x.get("text", "") if isinstance(x, dict) else x) for x in content)
    if isinstance(content, dict):
        return _text(content.get("content") or content.get("text") or content.get("output") or "")
    return ""


def _codex_output(raw: object) -> tuple[str, bool]:
    """The command's output and whether it exited non-zero, from either Codex output shape."""
    out = raw if isinstance(raw, str) else json.dumps(raw)
    try:
        wrapped = json.loads(out)
    except ValueError:
        wrapped = None
    if isinstance(wrapped, dict) and isinstance(wrapped.get("output"), str):
        meta = wrapped.get("metadata")
        code = meta.get("exit_code") if isinstance(meta, dict) else None
        return wrapped["output"], code not in (None, 0)
    m = _EXIT.search(out)
    _, sep, body = out.partition("\nOutput:\n")
    return (body if sep else out), bool(m and m.group(1) != "0")


def _read_calls(path: Path) -> list[dict]:
    """Shell commands mentioning pland, in order, each with its output and error flag."""
    data = path.read_bytes()
    if b"pland" not in data:
        return []
    calls: dict = {}
    for line in data.splitlines():
        # Parse only commands mentioning pland and the results answering them.
        is_call = b"pland" in line and (b"tool_use" in line or b"function_call" in line)
        ids = {i.decode(errors="replace") for i in _RESULT_ID.findall(line)} if calls else set()
        if not (is_call or not ids.isdisjoint(calls)):
            continue
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if not isinstance(o, dict):
            continue
        msg = o.get("message")
        if isinstance(msg, dict) and isinstance(msg.get("content"), list):  # Claude Code
            for c in msg["content"]:
                if not isinstance(c, dict):
                    continue
                inp = c.get("input") if c.get("type") == "tool_use" else None
                cmd = inp.get("command") if isinstance(inp, dict) else None
                if isinstance(cmd, str) and "pland" in cmd:
                    calls[c.get("id")] = {"cmd": cmd, "out": None, "err": False}
                elif c.get("type") == "tool_result" and c.get("tool_use_id") in calls:
                    call = calls[c["tool_use_id"]]
                    call["out"], call["err"] = _text(c.get("content")), bool(c.get("is_error"))
        p = o.get("payload") if isinstance(o.get("payload"), dict) else o  # Codex
        if p.get("type") == "function_call":
            try:
                args = json.loads(p.get("arguments") or "{}")
            except (TypeError, ValueError):
                args = {}
            cmd = (args.get("cmd") or args.get("command")) if isinstance(args, dict) else None
            if isinstance(cmd, list):
                cmd = " ".join(map(str, cmd))
            if isinstance(cmd, str) and "pland" in cmd:
                calls[p.get("call_id")] = {"cmd": cmd, "out": None, "err": False}
        elif p.get("type") == "function_call_output" and p.get("call_id") in calls:
            calls[p["call_id"]]["out"], calls[p["call_id"]]["err"] = _codex_output(p.get("output"))
    return list(calls.values())


def _is_lookup(args: str) -> bool:
    try:
        tokens = shlex.split(args)
    except ValueError:
        tokens = args.split()
    flags, positional, skip = [], [], False
    for t in tokens:
        if skip or t.startswith("$("):
            skip = False
            continue
        if t == "--profile":
            skip = True
        elif t.startswith("-"):
            flags.append(t.split("=")[0])
        else:
            positional.append(t)
    return "--help" in flags or "-h" in flags or bool(positional and positional[0] in _LOOKUPS)


def _category(out: str) -> str:
    """A failed call's cause as one of a fixed set of labels; never text from the output."""
    if "No such command" in out:
        return "unknown-command"
    if "No such option" in out:
        return "unknown-option"
    if re.search(r"Missing (argument|option|parameters)", out):
        return "missing-parameters"
    if m := _STATUS.search(out):
        return f"http-{m.group(1) or m.group(2)}"
    if "Traceback" in out and (types := _EXCEPTION.findall(out)):
        return f"traceback-{types[-1]}"
    return "other"


def _in_agent_script(out: str) -> bool:
    """The failure came from the agent's own jq/Python post-processing, not from pland."""
    if re.search(r"^jq: error", out, re.M):
        return True
    return "Traceback" in out and "pland_cli" not in out


def _quantile(sizes: list[int], p: float) -> int:
    return sizes[min(len(sizes) - 1, int(p * len(sizes)))] if sizes else 0


def analyze(files: list[Path]) -> dict:
    sessions = calls = lookups = failed = in_scripts = piped = bypass = 0
    sizes: list[int] = []
    categories: Counter[str] = Counter()
    for path in files:
        seen, raw_http = False, 0
        for call in _read_calls(path):
            cmd, out = call["cmd"], call["out"] or ""
            m = _PLAND.search(cmd)
            if not m:
                raw_http += bool(_BYPASS.search(cmd))
                continue
            seen, calls = True, calls + 1
            if _is_lookup(m.group(1)):
                lookups += 1
                continue
            piped += bool(_PIPED.search(cmd))
            if call["out"] is not None:
                sizes.append(len(out))
            if call["err"] or _ERROR.search(out[:3000]):
                failed += 1
                in_scripts += _in_agent_script(out)
                categories[_category(out)] += 1
        sessions += seen
        # Raw HTTP is a bypass only where the agent also used the CLI (the scope of spec 3.4);
        # elsewhere it is usually code being written against the API.
        bypass += raw_http if seen else 0
    sizes.sort()
    return {
        "sessions": sessions,
        "calls": calls,
        "lookups": lookups,
        "use": calls - lookups,
        "failed": failed,
        "failed_in_agent_scripts": in_scripts,
        "piped": piped,
        "output_chars": {
            "median": _quantile(sizes, 0.5),
            "p90": _quantile(sizes, 0.9),
            "max": sizes[-1] if sizes else 0,
        },
        "bypass": bypass,
        "error_categories": dict(categories),
    }


def in_repo(path: Path) -> bool:
    """Whether the session's first recorded working directory lies inside this repo."""
    with path.open("rb") as f:
        for line in f:
            if m := _CWD.search(line):
                cwd = Path(m.group(1).decode(errors="replace"))
                return cwd == REPO or REPO in cwd.parents
    return False


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", type=Path, help="file with transcript paths, one per line")
    args = parser.parse_args(argv)
    if args.list:
        files = [Path(x.strip()) for x in args.list.read_text().splitlines() if x.strip()]
    else:
        roots = [Path.home() / ".claude" / "projects", Path.home() / ".codex" / "sessions"]
        files = [f for r in roots for f in sorted(r.rglob("*.jsonl")) if not in_repo(f)]
    print(json.dumps(analyze(files), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
