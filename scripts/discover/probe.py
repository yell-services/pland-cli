"""Read-only probes against the live pland API.

The only methods sent are GET and the non-existent ``PROBE``, which never runs
a handler: the router answers either "Not found." (no route) or "Method not
allowed. Must be one of: ..." (the methods it registers). Response bodies are
never printed or stored; only status codes and ``errors[].message`` are read.

    uv run python -I scripts/discover/probe.py dead
"""

from __future__ import annotations

import argparse
import re
import sys
import time

import httpx

from pland_cli._codegen.spec import load_spec
from pland_cli.core.client import _retry_after
from pland_cli.core.config import resolve_config

DUMMY_ID = "0" * 24
_METHODS = ("get", "post", "put", "patch", "delete")
_ALLOWED = re.compile(r"Method not allowed\. Must be one of: (.+)")
_PLACEHOLDER = re.compile(r"\{([^}]+)\}")


def parse_allowed(message: str) -> set[str] | None:
    """Methods from a PROBE answer: None = no route, set() = route exists, methods unknown."""
    if message.strip() == "Not found.":
        return None
    match = _ALLOWED.search(message)
    if not match:
        return set()
    return {m.strip(" .").upper() for m in match.group(1).split(",") if m.strip(" .")}


def fill_path(path: str, enums: dict[str, str]) -> str:
    """Replace each ``{placeholder}`` with its enum value if known, else a dummy ObjectId."""
    return _PLACEHOLDER.sub(lambda m: enums.get(m.group(1), DUMMY_ID), path)


def probe_methods(client: httpx.Client, path: str) -> set[str] | None:
    """Send ``PROBE path`` and return what the router says it serves there."""
    resp = client.request("PROBE", path)
    for attempt in range(5):
        if resp.status_code != 429:
            break
        time.sleep(_retry_after(resp.headers.get("Retry-After"), attempt))
        resp = client.request("PROBE", path)
    # An auth or server failure says nothing about the route; reading it as
    # "route exists" would hide every dead operation.
    if resp.status_code in (401, 403, 429) or resp.status_code >= 500:
        raise RuntimeError(f"PROBE {path}: HTTP {resp.status_code}")
    try:
        errors = resp.json().get("errors") or []
    except ValueError:
        errors = []
    return parse_allowed("; ".join(e.get("message", "") for e in errors))


def _path_enums(op: dict) -> dict[str, str]:
    return {p["name"]: str(p["schema"]["enum"][0]) for p in op.get("parameters") or []
            if p.get("in") == "path" and (p.get("schema") or {}).get("enum")}


def dead(client: httpx.Client) -> list[tuple[str, str]]:
    """Every (METHOD, path) of load_spec() the live router does not serve."""
    seen: dict[str, set[str] | None] = {}
    result = []
    for path, ops in load_spec()["paths"].items():
        for method, op in ops.items():
            if method not in _METHODS:
                continue
            url = fill_path(path, _path_enums(op))
            if url not in seen:
                seen[url] = probe_methods(client, url)
            allowed = seen[url]
            if allowed is None or (allowed and method.upper() not in allowed):
                result.append((method.upper(), path))
    return result


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mode", choices=["dead"])
    parser.parse_args(argv)
    cfg = resolve_config()
    if not cfg.api_key:
        print("No API key configured (PLAND_API_KEY or `pland auth set-key`).", file=sys.stderr)
        return 1
    headers = {"x-API-Key": cfg.api_key.strip()}
    with httpx.Client(base_url=cfg.base_url, headers=headers, timeout=60.0) as client:
        for method, path in dead(client):
            print(method, path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
