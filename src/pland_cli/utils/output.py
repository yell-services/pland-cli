from __future__ import annotations

import json
import sys
from typing import Any, NoReturn

from rich.console import Console

USE_JSON = False
_console = Console()
_err_console = Console(stderr=True)


def set_json(enabled: bool) -> None:
    global USE_JSON
    USE_JSON = enabled


def _dumps(data: Any) -> str:
    return json.dumps(data, indent=2, default=str, ensure_ascii=False)


def out(data: Any) -> None:
    """Success output. With --json raw JSON, otherwise rich-highlighted JSON."""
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
