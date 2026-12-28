"""Run many spec operations from one file behind a single risk gate."""
from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import click

from pland_cli._codegen.extract import Operation, extract_operations
from pland_cli._codegen.runtime import dry_run_payload, resolve_base_url
from pland_cli._codegen.security import risk_of
from pland_cli._codegen.spec import load_spec
from pland_cli.core import guard
from pland_cli.enrichment.registry import enrich, get_client
from pland_cli.utils import output as out_mod

RISK_ORDER = {"free": 0, "confirm": 1, "critical": 2}
MARKER = {"free": "🟢", "confirm": "🟡", "critical": "🔴"}


def max_risk(risks: list[str]) -> str:
    """Highest risk level in the list; "free" for an empty list."""
    highest = "free"
    for risk in risks:
        if risk not in RISK_ORDER:
            raise ValueError(f"unknown risk level: {risk!r}")
        if RISK_ORDER[risk] > RISK_ORDER[highest]:
            highest = risk
    return highest


@dataclass
class ResolvedEntry:
    index: int
    group: str
    command: str
    method: str
    path: str
    risk: str
    data: dict | None


@lru_cache(maxsize=1)
def _operation_index() -> dict[tuple[str, str], Operation]:
    return {(op.group, op.command): op for op in extract_operations(load_spec())}


def resolve_entries(entries: list) -> list[ResolvedEntry]:
    """Resolve raw entries against the spec. Raises on the first bad entry."""
    index = _operation_index()
    resolved: list[ResolvedEntry] = []
    for i, raw in enumerate(entries):
        if not isinstance(raw, dict):
            raise click.ClickException(f"entry {i}: must be a JSON object")
        group, command = str(raw.get("group")), str(raw.get("command"))
        op = index.get((group, command))
        if op is None:
            raise click.ClickException(f"entry {i}: unknown command '{group} {command}'")
        # A missing key and an explicit null both mean "no path arguments";
        # anything else that is not a list is an error, including falsy values.
        args = raw.get("args")
        if args is None:
            args = []
        if not isinstance(args, list):
            raise click.ClickException(f"entry {i}: 'args' must be a JSON array")
        if len(args) != len(op.path_params):
            raise click.ClickException(
                f"entry {i}: expects {len(op.path_params)} path argument"
                f"{'s' if len(op.path_params) != 1 else ''}, got {len(args)}"
            )
        path = op.path
        for param, value in zip(op.path_params, args):
            # A path argument is a single URL segment. Letting one carry '/'
            # would let it walk to another endpoint (httpx normalises '..'
            # client-side), so the gate would classify a request that is never
            # the one actually sent.
            if "/" in str(value) or str(value) == "..":
                raise click.ClickException(
                    f"entry {i}: path argument {value!r} must not contain '/' or be '..'")
            path = path.replace("{" + param["name"] + "}", str(value))
        # An entry carries only group/command/args/data, so an operation whose
        # query parameters are mandatory can never be expressed completely.
        # Sending it anyway would let the server decide what the missing half
        # meant, so refuse it for every method — GET included.
        required_qp = [p["name"] for p in op.query_params if p.get("required")]
        if required_qp:
            raise click.ClickException(
                f"entry {i}: '{op.group} {op.command}' requires query parameters {required_qp}, "
                f"which a batch entry cannot express — run it individually"
            )
        # The same function the generator bakes into each command, so the tier
        # cannot drift between generated commands and batch.
        risk = risk_of(op.method, op.path, op.tag)
        data = raw.get("data")
        if data is not None and not isinstance(data, dict):
            raise click.ClickException(f"entry {i}: 'data' must be a JSON object")
        # a GET sends no body, so a preview showing one would describe another request
        if data is not None and op.method == "get":
            raise click.ClickException(
                f"entry {i}: '{op.group} {op.command}' is a GET and takes no 'data'")
        resolved.append(ResolvedEntry(
            index=i, group=op.group, command=op.command, method=op.method,
            path=path, risk=risk, data=data,
        ))
    return resolved


def format_plan(entries: list[ResolvedEntry]) -> str:
    """Human-readable summary shown before the risk gate."""
    lines = [f"Plan: {len(entries)} operations"]
    counts: dict[tuple[str, str], list[ResolvedEntry]] = {}
    for entry in entries:
        counts.setdefault((entry.group, entry.command), []).append(entry)
    for (group, command), group_entries in counts.items():
        risk = group_entries[0].risk
        if group_entries[0].method == "delete":
            for entry in group_entries:
                lines.append(f"  [{entry.index}] {group} {command}  {entry.path}  {MARKER[risk]}")
        else:
            lines.append(f"  {len(group_entries):>3} x  {group} {command}  {MARKER[risk]}")
    return "\n".join(lines)


def execute(client, entries: list[ResolvedEntry]) -> tuple[int, list[dict]]:
    """Run the entries in order and stop at the first failure.

    Entries can depend on each other: a release that replaces a deleted payroll row
    pays the day twice when the delete failed. So nothing after a failure is sent, and
    the entries from `succeeded + len(failures)` on did not run.

    Runs with no per-entry risk gate: the batch is gated once, up front.
    guard.audit() still records one line per executed operation.
    """
    succeeded = 0
    failures: list[dict] = []
    for entry in entries:
        try:
            # the body exactly as the dry run shows it, DELETE included
            if entry.method == "get":
                client.get(entry.path)
            else:
                getattr(client, entry.method)(entry.path, json=entry.data)
        except Exception as exc:  # whatever broke, the report of what is done must come out
            status = getattr(exc, "status", 0)
            failures.append({
                "index": entry.index, "group": entry.group, "command": entry.command,
                "path": entry.path, "status": status,
                "detail": getattr(exc, "detail", None) or str(exc) or type(exc).__name__,
                # only a 3xx/4xx is a refusal; without an answer, or with a server error,
                # pland may have carried the request out
                "mayHaveGoneThrough": status == 0 or status >= 500,
            })
            decision = "batch_failed"
        else:
            succeeded += 1
            decision = "batch_ok"
        guard.audit({
            "method": entry.method.upper(), "path": entry.path,
            "risk": entry.risk, "decision": decision, "batch_index": entry.index,
        })
        if failures:
            break
    return succeeded, failures


def _next_step(failure: dict) -> str:
    """What to do after a stop, in the same words for the text and the JSON report."""
    index = failure["index"]
    uncertain = (
        f"Entry [{index}] was not clearly refused, so it may have gone through. "
        f"Look the record up before you send it again. "
        if failure["mayHaveGoneThrough"] else "")
    return (f"{uncertain}Do not run this file again: the entries before [{index}] are done. "
            f"Look up the current state, then write a new file with what is missing.")


def _span(entries: list[ResolvedEntry]) -> str:
    if not entries:
        return "none"
    first, last = entries[0].index, entries[-1].index
    return f"[{first}]" if first == last else f"[{first}] to [{last}]"


def _gate_token(entries: list[ResolvedEntry], risk: str) -> str | None:
    """The token the real run will ask for, so --dry-run can name it."""
    if risk == "free":
        return None
    gate = next(e for e in entries if e.risk == risk)
    return guard._resource_token(gate.path)


@enrich("batch", "run", new=True)
@click.command()
@click.option("--file", "file_", required=True, type=click.Path(exists=True, dir_okay=False),
              help="JSON file holding an array of operations.")
@click.option("--dry-run", is_flag=True, help="Print the plan and exit without asking.")
@click.option("--yes", "assume_yes", is_flag=True,
              help="Skip a 🟡 confirmation. Has no effect on 🔴.")
@click.option("--confirm", "confirm_token", metavar="TOKEN",
              help="Pass the confirmation token instead of typing it at a terminal. "
                   "For a caller without a TTY that has the user's explicit go; the "
                   "token still has to match. --dry-run prints the one to use.")
@click.pass_context
def batch_run(ctx: click.Context, file_: str, dry_run: bool, assume_yes: bool,
              confirm_token: str | None) -> None:
    """Run many operations from a file behind a single risk gate.

    The entries run in file order. The run stops at the first one that fails, and
    nothing after it is sent; the report names what is done, what failed and what did
    not run. Do not run the same file again then, since the entries before the failure
    are done: look up the current state and write a new file with what is missing, with
    its own --dry-run and go. An entry without an answer (timeout, dropped connection)
    may have gone through.
    """
    out_mod.set_json(ctx.obj.get("as_json", False))
    try:
        raw = json.loads(Path(file_).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise click.ClickException(f"{file_} is not valid JSON: {exc}") from exc
    if not isinstance(raw, list):
        raise click.ClickException(f"{file_} must hold a JSON array of operations")

    entries = resolve_entries(raw)
    risk = max_risk([e.risk for e in entries])
    # The plan is always shown before the gate, but it must not pollute the
    # machine-readable stream: under --json it goes to stderr.
    click.echo(format_plan(entries), err=out_mod.USE_JSON)
    if dry_run:
        if out_mod.USE_JSON:
            # Each entry as the request it would send, in the same shape a
            # single command's --dry-run prints. The text plan groups and
            # summarises for a human; an agent needs to read every request.
            base_url = resolve_base_url(ctx)
            out_mod.out({
                "dry_run": True,
                "count": len(entries),
                "risk": risk,
                "confirmToken": _gate_token(entries, risk),
                "operations": [
                    {"index": e.index, "group": e.group, "command": e.command,
                     "risk": e.risk,
                     **dry_run_payload(base_url, e.method, e.path, body=e.data)}
                    for e in entries
                ],
            }, project_fields=False)
        else:
            token = _gate_token(entries, risk)
            if token:
                click.echo(f"Run it with: --confirm {token}")
        return

    if risk != "free":
        # Gate on the actual riskiest operation, so prompt label and audit line
        # name a real request rather than a synthetic one.
        gate = next(e for e in entries if e.risk == risk)
        guard.enforce(method=gate.method, path=gate.path, risk=risk,
                      draftable=None, assume_yes=assume_yes,
                      confirm_token=confirm_token)

    succeeded, failures = execute(get_client(ctx), entries)
    not_run = entries[succeeded + len(failures):]
    if out_mod.USE_JSON:
        report: dict = {
            "succeeded": succeeded, "failed": len(failures), "failures": failures,
            "notRun": [{"index": e.index, "group": e.group, "command": e.command,
                        "path": e.path} for e in not_run],
        }
        if failures:
            report["hint"] = _next_step(failures[0])
        # the run report, and with failures the error report: --fields must not drop it
        out_mod.out(report, project_fields=False)
    elif not failures:
        click.echo(f"Done: {succeeded} succeeded, 0 failed")
    else:
        failure = failures[0]
        # status 0 is execute()'s sentinel for "never got an HTTP response".
        status = failure["status"] or "no response"
        click.echo(f"Stopped at the first failure: {succeeded} succeeded, 1 failed, "
                   f"{len(not_run)} not run")
        click.echo(f"  succeeded: {_span(entries[:succeeded])}")
        click.echo(f"  failed: [{failure['index']}] {failure['group']} {failure['command']}"
                   f"  {failure['path']}  {status}  {failure['detail']}")
        click.echo(f"  not run: {_span(not_run)}")
        click.echo(_next_step(failure))
    if failures:
        ctx.exit(1)
