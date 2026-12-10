"""Turn the dashboard's routes into candidates for openapi.discovered.yaml.

Reads out/routes.json (written by extract.mjs), drops every route the legacy or
upstream spec already has, probes the rest live and writes out/candidates.yaml
(OpenAPI ``paths`` of the live routes) and out/candidates.md (live and dropped
routes as tables). Prints the must-have routes of
tests/fixtures/discovered_must_have.tsv that are not live candidates.

Probing sends only GET and the non-existent ``PROBE`` (see probe.py). A read is
probed with GET and dummy ids; a write, or a read whose path looks like an action
(``syncSumUp``, ``sendAsync``), only with PROBE and kept only if the method the
dashboard uses is in the allowed list. A GET answering "Not found." or 5xx is
re-checked with PROBE: a handler can answer "Not found." for a missing entity.
A route behind an auth guard (401/403 on PROBE) stays a candidate, flagged
unverified. Only status codes and ``errors[].message`` are kept, for a 2xx the
JSON type.

    uv run python -I scripts/discover/build_candidates.py [--no-probe]
"""

from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import re
import sys
import time
from collections.abc import Sequence
from pathlib import Path

import httpx
import yaml

from pland_cli._codegen.spec import load_spec
from pland_cli.core.client import _retry_after
from pland_cli.core.config import resolve_config

_HERE = Path(__file__).resolve().parent
_OUT = _HERE / "out"
_MUST_HAVE = _HERE.parents[1] / "tests" / "fixtures" / "discovered_must_have.tsv"

# probe.py is a script, not a package module; -I keeps its directory off sys.path.
_probe_spec = importlib.util.spec_from_file_location("probe", _HERE / "probe.py")
assert _probe_spec and _probe_spec.loader
probe = importlib.util.module_from_spec(_probe_spec)
_probe_spec.loader.exec_module(probe)

_METHODS = ("get", "post", "put", "patch", "delete")
_PLACEHOLDER = re.compile(r"\{[^}]*\}")
# Path params that are keys, not ids: a dummy id would read "Not found." in the handler.
_KEYS = {"key": "invoice", "entity": "objects"}
# A read whose sub-path segment or frontend method starts with a verb may act
# (`syncSumUp`, `bustCompanyCache`); it gets PROBE only.
_ACTION = re.compile(
    r"^(sync|send|trigger|refresh|generate|create|delete|remove|reset|logout|connect|disconnect"
    r"|start|stop|run|execute|import|accept|decline|approve|cancel|activate|deactivate|revoke"
    r"|renew|invite|notify|provision|checkout|charge|release|lock|unlock|seed|apply|publish"
    r"|confirm|reopen|restore|retry|grant|archive|dissolve|duplicate|copy|mark|toggle|verify"
    r"|subscribe|unsubscribe|bust|clear|flush|invalidate|recalculate|process)(?![a-z])")


def normalize(path: str) -> str:
    """Placeholder names do not matter for identity; a trailing slash does."""
    return _PLACEHOLDER.sub("{}", path)


def subtract(routes: list[dict], spec: dict) -> list[dict]:
    """The routes whose method + normalized path is in no operation of ``spec``."""
    known = {(method, normalize(path)) for path, ops in spec["paths"].items()
             for method in ops if method in _METHODS}
    return [r for r in routes if (r["method"].lower(), normalize(r["path"])) not in known]


def _messages(resp: httpx.Response) -> str:
    try:
        errors = resp.json().get("errors") or []
    except (ValueError, AttributeError):
        return ""
    return "; ".join(e.get("message", "") for e in errors if isinstance(e, dict))[:200]


def _get(client: httpx.Client, url: str) -> httpx.Response:
    resp = client.get(url)
    for attempt in range(5):
        if resp.status_code != 429:
            break
        time.sleep(_retry_after(resp.headers.get("Retry-After"), attempt))
        resp = client.get(url)
    if resp.status_code == 429:
        raise RuntimeError(f"GET {url}: HTTP 429")
    return resp


def _shape(resp: httpx.Response) -> str:
    if "json" not in resp.headers.get("content-type", ""):
        return "file" if resp.content else "empty"
    try:
        body = resp.json()
    except ValueError:
        return "empty"
    return "array" if isinstance(body, list) else "object" if isinstance(body, dict) else "value"


def is_action(path: str, fn: str) -> bool:
    segments = [s for s in path.split("/")[2:] if s and "{" not in s]
    return any(_ACTION.match(s) for s in [*segments, fn])


def probe_route(client: httpx.Client, method: str, path: str, fn: str = "") -> dict:
    """``{live, verified, status, message}`` for one route; the response body is never kept."""
    url = probe.fill_path(path, _KEYS)
    first = ""
    if method == "GET" and not is_action(path, fn):
        resp = _get(client, url)
        if resp.is_success:
            return {"live": True, "verified": True, "status": resp.status_code,
                    "message": _shape(resp)}
        msg = _messages(resp)
        if resp.status_code < 500 and resp.status_code not in (401, 403) and msg != "Not found.":
            return {"live": True, "verified": True, "status": resp.status_code, "message": msg}
        first = f"GET {resp.status_code} {msg}".strip()
    try:
        allowed = probe.probe_methods(client, url)
    except RuntimeError as exc:
        # An auth guard or server error in front of the router: the route stays a
        # candidate (it is called and did not answer "Not found."), flagged unverified.
        note = f"{first}; " if first else ""
        return {"live": True, "verified": False, "status": "unverified", "message": f"{note}{exc}"}
    if allowed is None:
        return {"live": False, "verified": True, "status": "PROBE", "message": "Not found."}
    note = f"{first}; " if first else ""
    if allowed and method not in allowed:
        return {"live": False, "verified": True, "status": "PROBE",
                "message": f"{note}{method} not allowed (only {', '.join(sorted(allowed))})"}
    served = ", ".join(sorted(allowed)) if allowed else "methods unknown"
    return {"live": True, "verified": True, "status": "PROBE",
            "message": f"{note}route serves {served}"}


def to_operation(route: dict, result: dict | None) -> dict:
    """OpenAPI operation for a candidate: params and body fields as the dashboard shows them."""
    params = [{"name": n[1:-1], "in": "path", "required": True, "schema": {"type": "string"}}
              for n in _PLACEHOLDER.findall(route["path"])]
    params += [{"name": q, "in": "query", "schema": {"type": "string"}} for q in route["query"]]
    op: dict = {}
    if params:
        op["parameters"] = params
    if route["body"]:
        op["requestBody"] = {"content": {"application/json": {"schema": {
            "type": "object", "properties": {b: {} for b in route["body"]}}}}}
    op["x-pland-frontend"] = {"service": route["service"], "fn": route["fn"],
                              "context": route["context"]}
    if result:
        op["x-pland-probe"] = {"status": result["status"], "message": result["message"]}
    return op


def _table(rows: Sequence[tuple[dict, dict | None]]) -> list[str]:
    lines = ["| method | path | live result | service.fn |", "|---|---|---|---|"]
    for route, result in rows:
        res = f"{result['status']} {result['message']}".strip() if result else "not probed"
        res = res.replace("|", "/")
        lines.append(f"| {route['method']} | `{route['path']}` | {res} | "
                     f"{route['service']}.{route['fn']} |")
    return lines


def must_have_missing(live: list[dict]) -> list[str]:
    have = {(r["method"], normalize(r["path"])) for r in live}
    missing = []
    for line in _MUST_HAVE.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        method, path = line.split("\t")[:2]
        if (method, normalize(path)) not in have:
            missing.append(f"{method} {path}")
    return missing


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--no-probe", action="store_true",
                        help="only subtract the spec; keep every remaining route")
    args = parser.parse_args(argv)
    routes = json.loads((_OUT / "routes.json").read_text(encoding="utf-8"))
    # load_spec(): the overlay's added routes are commands already; its dead ones get re-probed.
    new = subtract(routes, load_spec())
    results: list[tuple[dict, dict | None]] = []
    if args.no_probe:
        results = [(r, None) for r in new]
    else:
        cfg = resolve_config()
        if not cfg.api_key:
            print("No API key configured (PLAND_API_KEY or `pland auth set-key`).", file=sys.stderr)
            return 1
        headers = {"x-API-Key": cfg.api_key.strip()}
        with httpx.Client(base_url=cfg.base_url, headers=headers, timeout=60.0) as client:
            if not _get(client, "/users/self").is_success:
                print("GET /users/self failed: check the API key.", file=sys.stderr)
                return 1
            results = [(r, probe_route(client, r["method"], r["path"], r["fn"])) for r in new]

    live = [(r, res) for r, res in results if res is None or res["live"]]
    dropped = [(r, res) for r, res in results if res is not None and not res["live"]]
    paths: dict = {}
    for route, result in live:
        paths.setdefault(route["path"], {})[route["method"].lower()] = to_operation(route, result)
    probed = None if args.no_probe else datetime.date.today().isoformat()
    _OUT.mkdir(exist_ok=True)
    (_OUT / "candidates.yaml").write_text(
        yaml.safe_dump({"x-pland-probed": probed, "paths": paths}, sort_keys=False,
                       allow_unicode=True, width=120), encoding="utf-8")
    not_found = sum(1 for _, res in dropped if res and res["message"] == "Not found.")
    unverified = sum(1 for _, res in live if res and not res["verified"])
    summary = [f"- method+route pairs in the dashboard: {len(routes)}",
               f"- in neither legacy nor upstream spec (nor the overlay): {len(new)}",
               f"- live candidates: {len(live)} "
               f"({unverified} unverified: auth guard or server error)",
               f"- dropped: {len(dropped)} ({not_found} \"Not found.\", "
               f"{len(dropped) - not_found} method not served)"]
    md = ["# Dashboard route candidates", "", *summary, "", "## Live", "", *_table(live), "",
          "## Dropped", "", *_table(dropped), ""]
    (_OUT / "candidates.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(summary))
    missing = must_have_missing([r for r, _ in live])
    for m in missing:
        print("missing must-have:", m)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
