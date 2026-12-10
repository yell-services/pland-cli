from __future__ import annotations

import json
import keyword
import re

from pland_cli._codegen.extract import Operation
from pland_cli._codegen.naming import kebab
from pland_cli._codegen.security import draftable_for, risk_of

_PYTYPE = {"integer": "int", "number": "float", "boolean": "bool"}
_MAX_BODY_FIELDS = 25
_TS_NAME = re.compile(r"(from|to|start|end|until|dt[A-Z]\w*|\w*(From|To|Start|End|Until|Date|At|Time))")
_TS_DESC = re.compile(r"timestamp|epoch|millisecond", re.IGNORECASE)
_TS_UPPER = re.compile(r"(to|end|until)$", re.IGNORECASE)
TS_HELP = "Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin)."
# Where an operation's description comes from (x-pland-source), the last line of its help.
SOURCE_TEXT = {
    "documented": "documented by pland",
    "legacy": "documented by pland until 2026-11, still served",
    "discovered": "inferred from the pland dashboard, verified {verified}",
}

# Flags a generated leaf has itself or gets at runtime from cli.py (--json,
# --profile, --fields); a query parameter spelled like one would shadow it.
RESERVED_FLAGS = {"--json", "--profile", "--fields", "--data", "--file", "--output", "--dry-run",
                  "--yes", "--confirm", "--all", "--extra-params", "--help"}


def option_flags(name: str) -> list[str]:
    """Kebab-case flag first (what agents guess), then the 0.7.2 flag if it differs."""
    new, old = "--" + kebab(name), "--" + name.replace("_", "-")
    return [new] if new == old else [new, old]


def timestamp_kind(param: dict) -> str | None:
    """Bound kind ("lower" or "upper") of an epoch-ms integer parameter; None otherwise."""
    name = param["name"]
    if (param.get("schema") or {}).get("type") != "integer":
        return None
    if not (_TS_NAME.fullmatch(name) or _TS_DESC.search(param.get("description") or "")):
        return None
    return "upper" if _TS_UPPER.search(name) else "lower"


def _ident(name: str) -> str:
    out = re.sub(r"[^a-zA-Z0-9_]", "_", name)
    if keyword.iskeyword(out):
        out += "_"
    return out


def _group_var(group: str) -> str:
    return _ident(group) + "_group"


def _path_ident(name: str) -> str:
    """Identifier for a path parameter, matching what Click derives from it.

    Arguments are declared as ``@click.argument("USERID")`` and Click builds the
    parameter name by lowercasing that decl. A camelCase identifier such as
    ``userId`` therefore never receives its value and the command raises
    TypeError on invocation. Lowercase first, then run the keyword guard, so a
    path parameter named e.g. ``Class`` does not become the keyword ``class``.
    """
    return _ident(name.lower())


def render_command(op: Operation) -> str:
    risk = risk_of(op.method, op.path, op.tag)
    # A gated GET (one that deletes) is handled like a write: --dry-run and the gate.
    gated = risk in ("confirm", "critical")
    writes = op.method != "get" or gated
    # Many routes have no documented body fields; a write still takes one.
    takes_data = not op.is_multipart and (op.has_json_body or op.method != "get")
    marker = {"confirm": "🟡 ", "critical": "🔴 "}.get(risk, "")
    if marker:
        short = json.dumps((marker + (op.summary or ""))[:100], ensure_ascii=False)
        lines: list[str] = [
            f'@{_group_var(op.group)}.command("{op.command}", short_help={short})'
        ]
    else:
        lines = [f'@{_group_var(op.group)}.command("{op.command}")']
    sig_params: list[str] = []

    for p in op.path_params:
        arg = p["name"]
        lines.append(f'@click.argument("{arg.upper()}")')
        sig_params.append(_path_ident(arg))

    path_idents = set(sig_params)
    query_idents: dict[str, str] = {}
    taken: set[str] = set()
    for p in op.query_params:
        opt = p["name"]
        # A query parameter may share its name with a path parameter
        # (DELETE /emailAccounts/{id}/signature): the CLI keeps ID and --id,
        # the Python names have to differ.
        query_idents[opt] = _ident(opt) + ("_query" if _ident(opt) in path_idents else "")
        flags = option_flags(opt)
        for flag in flags:
            if flag in taken or flag in RESERVED_FLAGS:
                raise ValueError(f"flag collision in {op.group} {op.command}: {flag}")
            taken.add(flag)
        decls = ", ".join(f'"{f}"' for f in flags)
        schema = p.get("schema", {})
        help_txt = (p.get("description") or "")[:120]
        from_ref = p.get("from_ref", False)
        kind = timestamp_kind(p)
        extra = ""
        if kind:
            extra = ", type=Timestamp(upper=True)" if kind == "upper" else ", type=Timestamp()"
            help_txt = f"{help_txt} {TS_HELP}".lstrip()
        elif opt == "sort":
            extra = ", type=Sort()"
        elif "enum" in schema and from_ref:
            # Shared filter schemas may carry stale enums; the server validates.
            help_txt = f"{help_txt} Allowed: {', '.join(map(str, schema['enum']))}.".lstrip()
        elif "enum" in schema:
            choices = ", ".join(f'"{c}"' for c in schema["enum"])
            extra = f", type=click.Choice([{choices}])"
        elif schema.get("type") == "boolean" or (schema.get("type") in _PYTYPE and not from_ref):
            # A referenced number stays text as in 0.7.2: document numbers carry prefixes.
            extra = f", type={_PYTYPE[schema['type']]}"
        # Click 8.3+ counts an explicit default=None as a value: required=True never fires.
        default = "required=True" if p.get("required") else "default=None"
        # json.dumps emits the literal including quotes and escapes " properly —
        # a blind " -> ' swap would make JSON examples in help text unusable.
        help_lit = json.dumps(help_txt, ensure_ascii=False)
        lines.append(
            f'@click.option({decls}, "{query_idents[opt]}", {default}{extra}, help={help_lit})'
        )
        sig_params.append(query_idents[opt])

    if op.is_multipart:
        lines.append('@click.option("--file", "file_", type=click.Path(exists=True), help="File (multipart).")')
        sig_params.append("file_")
    elif takes_data:
        lines.append('@click.option("--data", default=None, help="Request body as a JSON string.")')
        sig_params.append("data")

    if op.returns_binary:
        lines.append('@click.option("--output", type=click.Path(), help="Write the response to a file.")')
        sig_params.append("output")

    # Every write gets --dry-run. A free one has no gate to clear, but agents pass
    # --yes/--confirm to it anyway: accept both hidden and ignore them.
    if writes:
        lines.append('@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")')
        sig_params.append("dry_run")
    if writes and not gated:
        lines.append('@click.option("--yes", is_flag=True, hidden=True, expose_value=False)')
        lines.append('@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)')
    if gated:
        lines.append('@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")')
        sig_params.append("assume_yes")
        lines.append('@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user\'s explicit go; the token still has to match.")')
        sig_params.append("confirm_token")

    is_list_get = not writes and not op.path_params and not op.returns_binary
    if is_list_get:
        lines.append('@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")')
        sig_params.append("fetch_all")

    lines.append('@click.option("--extra-params", default=None, help="Additional query params as JSON.")')
    sig_params.append("extra_params")
    lines.append("@click.pass_context")

    fn = f"_cmd_{_ident(op.group)}_{_ident(op.command)}"
    arglist = ", ".join(["ctx", *sig_params])
    lines.append(f"def {fn}({arglist}):")
    doc = op.summary
    if takes_data and (op.body_fields or op.body_schema):
        fields = sorted(op.body_fields, key=lambda f: not f[2])  # required first
        shown = [f"{n} ({t}, required)" if r else f"{n} ({t})"
                 for n, t, r in fields[:_MAX_BODY_FIELDS]]
        more = len(fields) - _MAX_BODY_FIELDS
        if more > 0:
            shown.append(f"… and {more} more")
        if shown:
            doc += "\n\n    Body fields (--data JSON): " + ", ".join(shown)
        target = (f"schema {op.body_schema}" if op.body_schema
                  else f"describe {op.group} {op.command}")
        doc += f"\n\n    Full schema: pland {target}"
    doc += "\n\n    Source: " + SOURCE_TEXT[op.source].format(verified=op.verified)
    lines.append(f'    """{doc}"""')
    lines.append("    from pland_cli._codegen.runtime import run_operation")
    qp = "{" + ", ".join(f'"{name}": {ident}' for name, ident in query_idents.items()) + "}"
    path_expr = '"' + op.path + '"'
    for p in op.path_params:
        path_expr = path_expr.replace("{" + p["name"] + "}", '" + ' + _path_ident(p["name"]) + ' + "')
    lines.append("    run_operation(")
    lines.append(f"        ctx, method={op.method!r}, path={path_expr},")
    fetch_arg = "fetch_all" if is_list_get else "False"
    lines.append(f"        query={qp}, extra_params=extra_params, fetch_all={fetch_arg},")
    body_arg = "data" if takes_data else "None"
    file_arg = "file_" if op.is_multipart else "None"
    out_arg = "output" if op.returns_binary else "None"
    dry_arg = "dry_run" if writes else "False"
    yes_arg = "assume_yes" if gated else "False"
    token_arg = "confirm_token" if gated else "None"
    draft = draftable_for(op.method, op.path, op.tag)
    draft_arg = f'"{draft}"' if draft else "None"
    lines.append(f"        data={body_arg}, file_={file_arg}, output={out_arg}, dry_run={dry_arg},")
    lines.append(f'        risk="{risk}", draftable={draft_arg}, assume_yes={yes_arg},')
    lines.append(f'        confirm_token={token_arg}, has_body={takes_data},')
    lines.append("    )")
    return "\n".join(lines)
