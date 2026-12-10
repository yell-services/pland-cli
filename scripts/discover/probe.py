"""Read-only probes against the live pland API.

The only methods sent are GET and the non-existent ``PROBE``, which never runs
a handler: the router answers either "Not found." (no route) or "Method not
allowed. Must be one of: ..." (the methods it registers). Response bodies are
never printed or stored; only status codes and ``errors[].message`` are read.

    uv run python -I scripts/discover/probe.py dead
    uv run python -I scripts/discover/probe.py required > required_params.yaml

``required`` prints the overlay's ``required_params`` section on stdout and the
skipped and unanswered operations plus counts on stderr.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
import time
from collections.abc import Callable
from pathlib import Path

import httpx
import yaml

from pland_cli._codegen.runtime import missing_params as parse_missing
from pland_cli._codegen.security import risk_of
from pland_cli._codegen.spec import _METHODS, _read, apply_overlay, load_layers, load_spec
from pland_cli.core.client import _retry_after
from pland_cli.core.config import resolve_config

DUMMY_ID = "0" * 24
_ALLOWED = re.compile(r"Method not allowed\. Must be one of: ([A-Z]+(?:, *[A-Z]+)*)")
_PLACEHOLDER = re.compile(r"\{([^}]+)\}")
# GETs that pass the read rule but are not pure reads: the download fills a
# template and can mail a copy (sendCopyToEmail).
_NOT_PURE = {"/templates/{id}/download"}


def parse_allowed(message: str) -> set[str] | None:
    """Methods from a PROBE answer: None = no route, set() = route exists, methods unknown."""
    if message.strip() == "Not found.":
        return None
    match = _ALLOWED.search(message)
    if not match:
        return set()
    return {m.strip() for m in match.group(1).split(",")}


def fill_path(path: str, enums: dict[str, str]) -> str:
    """Replace each ``{placeholder}`` with its enum value if known, else a dummy ObjectId."""
    return _PLACEHOLDER.sub(lambda m: enums.get(m.group(1), DUMMY_ID), path)


def _send(client: httpx.Client, method: str, path: str) -> httpx.Response:
    """One request, retried on 429; the last answer, whatever it is."""
    resp = client.request(method, path)
    for attempt in range(5):
        if resp.status_code != 429:
            break
        time.sleep(_retry_after(resp.headers.get("Retry-After"), attempt))
        resp = client.request(method, path)
    return resp


def _messages(resp: httpx.Response) -> str:
    try:
        errors = resp.json().get("errors") or []
    except (ValueError, AttributeError):
        return ""
    return "; ".join(str(e.get("message", "")) for e in errors if isinstance(e, dict))


def probe_methods(client: httpx.Client, path: str) -> set[str] | None:
    """Send ``PROBE path`` and return what the router says it serves there."""
    resp = _send(client, "PROBE", path)
    # An auth or server failure says nothing about the route; reading it as
    # "route exists" would hide every dead operation.
    if resp.status_code in (401, 403, 429) or resp.status_code >= 500:
        raise RuntimeError(f"PROBE {path}: HTTP {resp.status_code}")
    return parse_allowed(_messages(resp))


def _path_enums(op: dict) -> dict[str, str]:
    return {p["name"]: str(p["schema"]["enum"][0]) for p in op.get("parameters") or []
            if p.get("in") == "path" and (p.get("schema") or {}).get("enum")}


def dead(client: httpx.Client) -> list[tuple[str, str]]:
    """Every (METHOD, path) of load_spec() the live router does not serve."""
    # shortcut: a literal route shadowed by an {id} route that serves the same
    # method reads as served, since PROBE reaches the {id} route; compare with the
    # {id} sibling (build_candidates.probe_route) once such a route turns up.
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


def _sends_get() -> Callable[[str, str], bool]:
    """build_candidates.sends_get, the discovery sweep's read rule.

    Loaded late: build_candidates loads this module at import time.
    """
    spec = importlib.util.spec_from_file_location(
        "build_candidates", Path(__file__).with_name("build_candidates.py"))
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.sends_get


def base_spec() -> dict:
    """load_spec() without the overlay's required_params: what a sweep is measured against."""
    overlay = yaml.safe_load(_read("openapi.overlay.yaml") or "") or {}
    overlay.pop("required_params", None)
    return apply_overlay(load_layers(), overlay)


def required(client: httpx.Client, spec: dict, delay: float = 0.2) -> dict:
    """``required_params`` entries for the GET operations of ``spec`` that are pure reads.

    A pure read is a free GET that passes the read rule of build_candidates
    (``sends_get``); every other GET is skipped, writes are not looked at. Each
    read is sent once, without query parameters and with dummy path values.
    "Missing parameters. Required parameters are: a, b" makes a and b required;
    a 2xx makes every query parameter the spec marks required optional. Only
    differences from ``spec`` become entries. Any other answer (a rejected dummy
    id, 404, 403, ...) is unknown and yields nothing. A persistent 429 ends the
    sweep, keeping what was found so far.
    """
    sends_get = _sends_get()
    found: dict = {}
    result: dict = {"required_params": found, "skipped": [], "unknown": [], "probed": 0,
                    "stopped": None}
    for path, ops in spec["paths"].items():
        op = ops.get("get")
        if not isinstance(op, dict):
            continue
        tag = (op.get("tags") or ["Untagged"])[0]
        if (risk_of("get", path, tag) != "free" or path in _NOT_PURE
                or not sends_get(path, op.get("operationId") or "")):
            result["skipped"].append(f"GET {path}")
            continue
        if result["probed"]:
            time.sleep(delay)
        resp = _send(client, "GET", fill_path(path, _path_enums(op)))
        if resp.status_code == 429:
            result["stopped"] = f"GET {path}: HTTP 429"
            break
        result["probed"] += 1
        spec_required = [p["name"] for p in op.get("parameters") or []
                         if p.get("in") == "query" and p.get("required")]
        # A success body is never parsed: only error answers carry what we read.
        message = "" if resp.is_success else _messages(resp)
        names = parse_missing(message)
        if names:
            entry = {n: True for n in names if n not in spec_required}
        elif resp.is_success:
            entry = {n: False for n in spec_required}
        else:
            result["unknown"].append(f"GET {path}: {resp.status_code} {message}".strip())
            continue
        if entry:
            found[path] = {"get": entry}
    return result


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mode", choices=["dead", "required"])
    args = parser.parse_args(argv)
    cfg = resolve_config()
    if not cfg.api_key:
        print("No API key configured (PLAND_API_KEY or `pland auth set-key`).", file=sys.stderr)
        return 1
    headers = {"x-API-Key": cfg.api_key.strip()}
    with httpx.Client(base_url=cfg.base_url, headers=headers, timeout=60.0) as client:
        if args.mode == "dead":
            for method, path in dead(client):
                print(method, path)
            return 0
        # Without a working key every read answers 401 and the sweep learns nothing.
        if not client.get("/users/self").is_success:
            print("GET /users/self failed: check the API key.", file=sys.stderr)
            return 1
        result = required(client, base_spec())
    entries = result["required_params"]
    print(yaml.safe_dump({"required_params": entries}, sort_keys=False,
                         default_flow_style=None, width=120), end="")
    for line in result["skipped"]:
        print("skipped (not a pure read):", line, file=sys.stderr)
    for line in result["unknown"]:
        print("unknown:", line, file=sys.stderr)
    values = [v for e in entries.values() for v in e["get"].values()]
    print(f"probed {result['probed']}, skipped {len(result['skipped'])}, "
          f"unknown {len(result['unknown'])}, required found {values.count(True)}, "
          f"not required found {values.count(False)}", file=sys.stderr)
    if result["stopped"]:
        print("stopped early, output is partial:", result["stopped"], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
