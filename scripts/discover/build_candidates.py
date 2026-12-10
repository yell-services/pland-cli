"""Turn the dashboard's routes into candidates for openapi.discovered.yaml.

Reads out/routes.json (written by extract.mjs), drops every route the legacy or
upstream spec already has, probes the rest live and writes out/candidates.yaml
(OpenAPI ``paths`` of the live routes) and out/candidates.md (live and dropped
routes as tables). Prints the must-have routes of
tests/fixtures/discovered_must_have.tsv that are not live candidates.

Probing sends only GET and the non-existent ``PROBE`` (see probe.py). A real GET
(with dummy ids) goes only to a read whose frontend method starts with a read verb
(``getX``, ``loadX``, ...) and whose path has no action-like segment; every other
route gets PROBE only and is kept only if the method the dashboard uses is in the
allowed list. A GET answer counts as follows: 2xx is live; "Failed to parse Id:
<segment>" naming one of the path's own literal segments means a ``/{id}`` route
caught the request, and the route is dropped; "Method not allowed. ..." is read
like a PROBE answer; "Not found.", an empty message, 401/403 and 5xx are
re-checked with PROBE; any other 4xx message is live. A route kept by PROBE alone
whose last segment is literal and whose methods equal those of its ``{id}``
sibling may be caught by that route: it stays a candidate, flagged unverified, as
does a route behind an auth guard (401/403 on PROBE). Only status codes and
``errors[].message`` are kept, for a 2xx the JSON type.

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
# A real GET only goes to a read the dashboard names as one ...
_READ_FN = re.compile(r"^(get|list|load|fetch|find|search|count|has|is|download)(?![a-z])")
# ... on a path without an action-like segment (`syncSumUp`, `resendInvite`).
_ACTION = re.compile(
    r"^(sync|send|resend|trigger|refresh|generate|regenerate|create|delete|remove|reset|logout"
    r"|connect|disconnect|start|stop|run|execute|import|accept|decline|approve|cancel|activate"
    r"|deactivate|enable|disable|revoke|renew|invite|notify|provision|checkout|charge|release"
    r"|lock|unlock|seed|apply|publish|confirm|reopen|restore|retry|grant|archive|dissolve"
    r"|duplicate|copy|mark|toggle|verify|subscribe|unsubscribe|bust|clear|flush|invalidate"
    r"|recalculate|process|submit|sign|close|complete|assign|reassign|reschedule|join|update"
    r"|set|save|upload|announce|rerate)(?![a-z])")
_PARSE_ID = re.compile(r"Failed to parse Id: (\S+)")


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


def _literals(path: str) -> list[str]:
    return [seg for seg in path.split("/") if seg and "{" not in seg]


def sends_get(path: str, fn: str) -> bool:
    """A real GET only for a read the dashboard names as one, on a path without an action."""
    return bool(_READ_FN.match(fn)) and not any(_ACTION.match(seg) for seg in _literals(path))


def _caught_by_id(path: str, msg: str) -> bool:
    match = _PARSE_ID.search(msg)
    return match is not None and match.group(1).rstrip(".,;") in _literals(path)


def _verdict(method: str, allowed: set[str], note: str) -> dict:
    if method not in allowed:
        return {"live": False, "verified": True, "status": "PROBE",
                "message": f"{note}{method} not allowed (only {', '.join(sorted(allowed))})"}
    return {"live": True, "verified": True, "status": "PROBE",
            "message": f"{note}route serves {', '.join(sorted(allowed))}"}


def _sibling_methods(client: httpx.Client, url: str, cache: dict) -> set[str] | None:
    sibling = url.rsplit("/", 1)[0] + "/" + probe.DUMMY_ID
    if sibling not in cache:
        try:
            cache[sibling] = probe.probe_methods(client, sibling)
        except RuntimeError:
            cache[sibling] = None
    return cache[sibling]


def probe_route(client: httpx.Client, method: str, path: str, fn: str = "",
                cache: dict | None = None) -> dict:
    """``{live, verified, status, message}`` for one route; the response body is never kept."""
    url = probe.fill_path(path, _KEYS)
    note = ""
    if method == "GET" and sends_get(path, fn):
        resp = _get(client, url)
        if resp.is_success:
            return {"live": True, "verified": True, "status": resp.status_code,
                    "message": _shape(resp)}
        msg = _messages(resp)
        if _caught_by_id(path, msg):
            return {"live": False, "verified": True, "status": resp.status_code,
                    "message": f"caught by the {{id}} route: {msg}"}
        allowed = probe.parse_allowed(msg) if msg else None
        if allowed:
            return _verdict(method, allowed, f"GET {resp.status_code}: ")
        if (msg and allowed is not None and resp.status_code < 500
                and resp.status_code not in (401, 403)):
            return {"live": True, "verified": True, "status": resp.status_code, "message": msg}
        note = f"GET {resp.status_code} {msg}".strip() + "; "
    try:
        allowed = probe.probe_methods(client, url)
    except RuntimeError as exc:
        # An auth guard or server error in front of the router: the route stays a
        # candidate (it is called and did not answer "Not found."), flagged unverified.
        return {"live": True, "verified": False, "status": "unverified", "message": f"{note}{exc}"}
    if allowed is None:
        return {"live": False, "verified": True, "status": "PROBE", "message": "Not found."}
    if not allowed:
        return {"live": True, "verified": True, "status": "PROBE",
                "message": f"{note}route exists, methods unknown"}
    result = _verdict(method, allowed, note)
    # Without a GET, `/x/literal` answering exactly like `/x/{id}` may just be `/x/{id}`.
    last = path.rsplit("/", 1)[1]
    if result["live"] and last and "{" not in last and path.count("/") > 1:
        if _sibling_methods(client, url, cache if cache is not None else {}) == allowed:
            result.update(verified=False, status="unverified",
                          message=result["message"] + "; same methods as the {id} route next to it")
    return result


def unify_placeholders(routes: list[dict]) -> list[dict]:
    """One placeholder name per path across methods: key-like, else `id`, else the most common."""
    groups: dict[str, list[dict]] = {}
    for r in routes:
        groups.setdefault(normalize(r["path"]), []).append(r)
    out = []
    for norm, group in groups.items():
        chosen: list[str] = []
        for names in zip(*(_PLACEHOLDER.findall(r["path"]) for r in group)):
            seen = [n[1:-1].lstrip("_") or "id" for n in names]
            ranked = sorted(set(seen), key=lambda n: (n not in ("key", "token", "entity"),
                                                      n != "id", -seen.count(n), n))
            chosen.append(next((n for n in ranked if n not in chosen), f"{ranked[0]}{len(chosen)}"))
        names_iter = iter(chosen)
        path = re.sub(r"\{\}", lambda _m: "{" + next(names_iter) + "}", norm)
        out += [{**r, "path": path} for r in group]
    return out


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
    new = unify_placeholders(subtract(routes, load_spec()))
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
            cache: dict = {}
            results = [(r, probe_route(client, r["method"], r["path"], r["fn"], cache))
                       for r in new]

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
    caught = sum(1 for _, res in dropped if res and res["message"].startswith("caught by"))
    summary = [f"- method+route pairs in the dashboard: {len(routes)}",
               f"- in neither legacy nor upstream spec (nor the overlay): {len(new)}",
               f"- live candidates: {len(live)} ({unverified} unverified: auth guard, server "
               f"error, or same methods as the {{id}} route next to it)",
               f"- dropped: {len(dropped)} ({not_found} \"Not found.\", {caught} caught by an "
               f"{{id}} route, {len(dropped) - not_found - caught} method not served)"]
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
