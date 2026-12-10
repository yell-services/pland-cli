from __future__ import annotations

import json
import shlex

import click

from pland_cli._codegen.extract import Operation, extract_operations
from pland_cli._codegen.render import option_flags, timestamp_kind
from pland_cli._codegen.security import risk_of
from pland_cli._codegen.spec import load_spec
from pland_cli.find import enriched_risk, find_cmd
from pland_cli.utils import output as out_mod

_TS_FORMATS = ["epoch ms", "YYYY-MM-DD", "ISO datetime (naive = Europe/Berlin)"]
_SORT_FORMATS = ["field", "-field", "field:asc", "field:desc", 'JSON {"by": "field", "direction": 1}']


@click.command("schema")
@click.argument("NAME")
@click.pass_context
def schema_cmd(ctx: click.Context, name: str) -> None:
    """Show a schema definition from components/schemas."""
    out_mod.set_json(ctx.obj.get("as_json", False))
    schemas = (load_spec().get("components") or {}).get("schemas") or {}
    if name not in schemas:
        out_mod.out_err(404, "Unbekanntes Schema", name, exit_code=2)
    out_mod.out(schemas[name])


def _query_param(p: dict) -> dict:
    """Type and accepted formats as the generated option takes them (same order as render)."""
    schema = p.get("schema") or {}
    kind = timestamp_kind(p)
    formats: list[str] = []
    if kind:
        type_ = "timestamp"
        formats = _TS_FORMATS.copy()
        if kind == "upper":
            formats[1] = "YYYY-MM-DD (until the end of that day)"
    elif p["name"] == "sort":
        type_, formats = "sort", _SORT_FORMATS
    elif "enum" in schema:
        type_, formats = "string", [str(v) for v in schema["enum"]]
    elif schema.get("type") == "boolean" or (
            schema.get("type") in ("integer", "number") and not p.get("from_ref")):
        type_ = schema["type"]
    else:
        type_ = "string"
    return {"name": p["name"], "flags": option_flags(p["name"]), "type": type_,
            "required": bool(p.get("required")), "description": p.get("description") or "",
            "formats": formats}


def _example(group: str, command: str, cmd: click.Command, extra: list[str]) -> str:
    """The command line with its arguments and required options as placeholders."""
    parts = ["pland", group, command]
    for p in cmd.params:
        if isinstance(p, click.Argument):
            parts.append(f"<{p.human_readable_name}>")
        elif p.required:
            parts += [p.opts[0], f"<{p.opts[0].lstrip('-')}>"]
    return " ".join(parts + extra)


def _describe_op(op: Operation, cmd: click.Command) -> dict:
    extra = []
    if op.is_multipart:
        extra = ["--file", "<path>"]
    elif required := {n: f"<{t}>" for n, t, r in op.body_fields if r}:
        extra = ["--data", shlex.quote(json.dumps(required, ensure_ascii=False))]
    return {
        "group": op.group, "command": op.command, "method": op.method, "path": op.path,
        "risk": risk_of(op.method, op.path, op.tag), "source": op.source,
        "verified": op.verified, "summary": op.summary, "description": op.description,
        "path_params": [{"name": p["name"], "description": p.get("description") or ""}
                        for p in op.path_params],
        "query_params": [_query_param(p) for p in op.query_params],
        "body_fields": [{"name": n, "type": t, "required": r} for n, t, r in op.body_fields],
        "response_fields": op.response_fields,
        "example": _example(op.group, op.command, cmd, extra),
    }


def _describe_click(group: str, command: str, cmd: click.Command) -> dict:
    """An enriched or hand-written command, read from the Click tree: no method, no path."""
    summary, _, rest = (cmd.help or "").strip().partition("\n")
    return {
        "group": group, "command": command, "source": "enriched", "risk": enriched_risk(cmd),
        "summary": summary, "description": rest.strip(),
        # hidden = the global options every leaf accepts, not this command's own
        "options": [{"name": p.name, "flags": [*p.opts, *p.secondary_opts],
                     "type": "flag" if p.is_flag else p.type.name, "required": p.required,
                     "description": p.help or ""}
                    for p in cmd.params if isinstance(p, click.Option) and not p.hidden],
        "arguments": [p.name for p in cmd.params if isinstance(p, click.Argument)],
        "example": _example(group, command, cmd, []),
    }


@click.command("describe")
@click.argument("GROUP")
@click.argument("COMMAND")
@click.pass_context
def describe_cmd(ctx: click.Context, group: str, command: str) -> None:
    """Show everything a call needs: parameters with formats, body, risk, source, an example."""
    from pland_cli.cli import main as _root
    from pland_cli.enrichment.registry import OVERRIDES

    out_mod.set_json(ctx.obj.get("as_json", False))
    # the lookup the CLI itself does: group aliases (tours, objects) and get/get-by-id
    grp = _root.get_command(ctx, group)
    cmd = grp.get_command(ctx, command) if isinstance(grp, click.Group) else None
    if grp is None or cmd is None:
        out_mod.out_err(404, "Unbekannter Command", f"{group} {command}", exit_code=2)
        return
    group, command = grp.name or group, cmd.name or command
    if (group, command) not in {(g, c) for g, c, _ in OVERRIDES}:
        for op in extract_operations(load_spec()):
            if op.group == group and op.command == command:
                out_mod.out(_describe_op(op, cmd))
                return
    out_mod.out(_describe_click(group, command, cmd))


def register_meta(root: click.Group) -> None:
    root.add_command(schema_cmd)
    root.add_command(describe_cmd)
    root.add_command(find_cmd)
