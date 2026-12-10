from __future__ import annotations

import json
import sys
from typing import Any, NoReturn

from rich.console import Console

USE_JSON = False
FIELDS: list[str] | None = None
_console = Console()
_err_console = Console(stderr=True)


def set_json(enabled: bool) -> None:
    global USE_JSON
    USE_JSON = enabled


def _dumps(data: Any) -> str:
    return json.dumps(data, indent=2, default=str, ensure_ascii=False)


def set_fields(spec: str | None) -> None:
    """--fields "a,b.c": the dotted paths out() keeps; empty or None keeps everything."""
    global FIELDS
    FIELDS = [p.strip() for p in (spec or "").split(",") if p.strip()] or None


def project(data: Any, paths: list[str]) -> Any:
    """Keep only the dotted paths; a list projects each of its items.

    A path that does not resolve is skipped: a dict or list that matched
    nothing comes out as {} or [{}, ...] and is left out when nested; list
    items keep their place.
    """
    if isinstance(data, list):
        return [project(item, paths) for item in data]
    if not isinstance(data, dict):
        return data
    wanted: dict[str, list[str]] = {}
    for path in paths:
        head, _, rest = path.partition(".")
        wanted.setdefault(head, []).append(rest)
    picked: dict[str, Any] = {}
    for head, rests in wanted.items():
        if head not in data:
            continue
        value = data[head]
        if "" in rests:
            picked[head] = value
        elif isinstance(value, (dict, list)) and not _matched_nothing(sub := project(value, rests)):
            picked[head] = sub
    return picked


def _matched_nothing(projected: Any) -> bool:
    """{} or a list of only {}; [] and a partial match ([{"a": 1}, {}]) count as found."""
    return projected == {} or (
        isinstance(projected, list) and bool(projected) and all(i == {} for i in projected)
    )


def _top_level_keys(data: Any) -> list[str]:
    items = data if isinstance(data, list) else [data]
    return list(dict.fromkeys(k for item in items if isinstance(item, dict) for k in item))


def out(data: Any, *, project_fields: bool = True) -> None:
    """Success output. With --json raw JSON, otherwise rich-highlighted JSON.

    --fields projects the data first, in both modes. Dry-run previews pass
    project_fields=False: they show the request, not a response.
    """
    if FIELDS and project_fields:
        projected = project(data, FIELDS)
        if _matched_nothing(projected) and (keys := _top_level_keys(data)):
            print(f"--fields matched nothing. Top-level keys: {', '.join(keys)}", file=sys.stderr)
        data = projected
    if USE_JSON:
        print(_dumps(data))
    else:
        _console.print_json(_dumps(data))


def out_ok(message: str, data: dict | None = None) -> None:
    if USE_JSON:
        payload: dict = {"ok": True, "message": message}
        if data is not None:
            payload["data"] = data
        print(_dumps(payload))
    else:
        _console.print(f"[green]✓[/green] {message}")
        if data:
            _console.print_json(_dumps(data))


def _print_err_json(status: int | None, title: str, detail: str, raw: dict | None = None) -> None:
    error: dict[str, Any] = {"status": status, "title": title, "detail": detail}
    if raw:
        error["raw"] = raw
    print(_dumps({"ok": False, "error": error}), file=sys.stderr)


def out_fail(message: str, exit_code: int, detail: str = "") -> NoReturn:
    """A non-HTTP error (config, usage, guard): JSON with status null, else the bare message."""
    if USE_JSON:
        _print_err_json(None, message, detail)
    else:
        print(message, file=sys.stderr)
    sys.exit(exit_code)


def out_err(status: int, title: str, detail: str, raw: dict | None = None, exit_code: int = 1) -> None:
    if USE_JSON:
        _print_err_json(status, title, detail, raw)
    else:
        _err_console.print(f"[red]✗[/red] HTTP {status}: {title}")
        if detail:
            _err_console.print(f"  {detail}")
    sys.exit(exit_code)
