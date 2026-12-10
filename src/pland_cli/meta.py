from __future__ import annotations

import json
import shlex

import click

from pland_cli._codegen.extract import Operation, extract_operations
from pland_cli._codegen.naming import kebab
from pland_cli._codegen.render import option_flags, timestamp_kind
from pland_cli._codegen.security import risk_of
from pland_cli._codegen.spec import load_spec
from pland_cli.find import enriched_risk, find_cmd
from pland_cli.utils import output as out_mod

_TS_FORMATS = ["epoch ms", "YYYY-MM-DD", "ISO datetime (naive = Europe/Berlin)"]
_SORT_FORMATS = ["field", "-field", "field:asc", "field:desc", 'JSON {"by": "field", "direction": 1}']
# Example values: bare shell words the option types accept, and a body of the right shape.
_SAMPLE_DATE = "2026-01-01"
_JSON_SAMPLE: dict[str, object] = {"string": "", "integer": 0, "number": 0, "boolean": False,
                                   "array": [], "object": {}}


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


def _sample(type_: str, choices: list[str], placeholder: str) -> str:
    """A value of this type that parses as printed; strings get the placeholder."""
    if type_ == "timestamp":
        return _SAMPLE_DATE
    if type_ == "sort":
        return "-_id"
    if choices:
        return shlex.quote(choices[0])
    if type_ in ("integer", "number", "float"):
        return "1"
    if type_ == "boolean":
        return "true"
    if type_ in ("path", "file"):
        return "FILE"
    return placeholder


def _op_example(op: Operation, query: list[dict]) -> str:
    """The command line with path arguments, required options and the body filled in."""
    parts = ["pland", op.group, op.command,
             *(kebab(p["name"]).replace("-", "_").upper() for p in op.path_params)]
    for q in query:
        if q["required"]:
            parts += [q["flags"][0], _sample(q["type"], q["formats"], "VALUE")]
    if op.is_multipart:
        parts += ["--file", "FILE"]
    elif op.body_fields:
        fields = [f for f in op.body_fields if f[2]] or op.body_fields[:3]
        # a $ref (capitalised schema name) is an object in every body of the spec
        body = {n: _JSON_SAMPLE.get(t, {} if t[:1].isupper() else "") for n, t, _ in fields}
        parts += ["--data", shlex.quote(json.dumps(body))]
    return " ".join(parts)


def _click_example(group: str, command: str, cmd: click.Command) -> str:
    """The command line with arguments and required options of a hand-written command."""
    parts = ["pland", group, command]
    for p in cmd.params:
        choices = [str(c) for c in getattr(p.type, "choices", [])]
        if isinstance(p, click.Argument):
            parts.append(_sample(p.type.name, choices, (p.name or "").upper()))
        elif p.required:
            # enriched date options are text that their help says is YYYY-MM-DD
            date = "YYYY-MM-DD" in (getattr(p, "help", None) or "")
            parts += [p.opts[0], _SAMPLE_DATE if date else _sample(p.type.name, choices, "VALUE")]
    return " ".join(parts)


def _describe_op(op: Operation) -> dict:
    query = [_query_param(p) for p in op.query_params]
    return {
        "group": op.group, "command": op.command, "method": op.method, "path": op.path,
        "risk": risk_of(op.method, op.path, op.tag), "source": op.source,
        "verified": op.verified, "summary": op.summary, "description": op.description,
        "path_params": [{"name": p["name"], "description": p.get("description") or ""}
                        for p in op.path_params],
        "query_params": query,
        "body_fields": [{"name": n, "type": t, "required": r} for n, t, r in op.body_fields],
        "response_fields": op.response_fields,
        "example": _op_example(op, query),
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
        "example": _click_example(group, command, cmd),
    }


@click.command("describe")
@click.argument("GROUP")
@click.argument("COMMAND")
@click.pass_context
def describe_cmd(ctx: click.Context, group: str, command: str) -> None:
    """Show everything a call needs: parameters with formats, body, risk, source, an example."""
    from pland_cli.cli import main as _root

    out_mod.set_json(ctx.obj.get("as_json", False))
    # the lookup the CLI itself does: group aliases (tours, objects) and get/get-by-id
    grp = _root.get_command(ctx, group)
    cmd = grp.get_command(ctx, command) if isinstance(grp, click.Group) else None
    if not isinstance(grp, click.Group) or cmd is None:
        out_mod.out_err(404, "Unbekannter Command", f"{group} {command}", exit_code=2)
        return
    ops = {(op.group, op.command): op for op in extract_operations(load_spec())}
    out_mod.out(describe(grp, cmd, ops))


def describe(grp: click.Group, cmd: click.Command,
             ops: dict[tuple[str, str], Operation]) -> dict:
    """describe's output for a resolved command; ops by (group, command)."""
    from pland_cli.enrichment.registry import OVERRIDES

    group, command = grp.name or "", cmd.name or ""
    op = ops.get((group, command))
    if op and (group, command) not in {(g, c) for g, c, _ in OVERRIDES}:
        return _describe_op(op)
    return _describe_click(group, command, cmd)


def register_meta(root: click.Group) -> None:
    root.add_command(schema_cmd)
    root.add_command(describe_cmd)
    root.add_command(find_cmd)
