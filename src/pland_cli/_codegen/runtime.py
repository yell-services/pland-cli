from __future__ import annotations

import json
import re
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import click

from pland_cli.core.client import PlandError
from pland_cli.utils import output as out_mod

_MISSING = re.compile(r"Required parameters are: ([^;]*)")


def _build_params(query: dict, extra_params: str | None) -> dict | None:
    params = {k: v for k, v in query.items() if v is not None}
    if extra_params:
        try:
            params.update(json.loads(extra_params))
        except json.JSONDecodeError as e:
            raise click.BadParameter(f"--extra-params is not valid JSON: {e}") from e
    return params or None


def missing_params(detail: str) -> list[str] | None:
    """Names from "Missing parameters. Required parameters are: a, b"; None for any other message."""
    match = _MISSING.search(detail)
    names = [n.strip(" .") for n in match.group(1).split(",")] if match else []
    return [n for n in names if n] or None


def missing_param_hint(detail: str, query_names: Iterable[str], has_body: bool) -> str | None:
    """What to pass for the parameters a "Missing parameters" answer names."""
    from pland_cli._codegen.render import option_flags

    names = missing_params(detail) or []
    query = set(query_names)
    parts = []
    flags = [option_flags(n)[0] for n in names if n in query]
    if flags:
        parts.append("Pass " + " ".join(f"{f} …" for f in flags))
    body = [n for n in names if n not in query]
    if body and has_body:
        parts.append("Add to --data: " + ", ".join(body))
    return "; ".join(parts) or None


def resolve_base_url(ctx: click.Context) -> str:
    """The base URL a real run would target, from the config the client uses.

    Resolved once per command: a batch dry run would otherwise re-read and
    re-parse config.toml for every entry in the file.
    """
    from pland_cli.core.config import resolve_config

    try:
        return resolve_config(profile=ctx.obj.get("profile")).base_url
    except ValueError as e:
        raise click.ClickException(str(e)) from e


def dry_run_payload(base_url: str, method: str, path: str,
                    params: dict | None = None, body: Any = None,
                    file_: str | None = None) -> dict[str, Any]:
    """The request as data — what would go out, without going out.

    Carries the full URL rather than the path alone: a preview that cannot tell
    prod from beta is worth little before a write lands in a payroll system.
    """
    payload: dict[str, Any] = {
        "method": method.upper(),
        "url": base_url.rstrip("/") + "/" + path.lstrip("/"),
        "path": path,
        "params": params,
        "body": body,
    }
    if file_:
        payload["file"] = Path(file_).name
    return payload


def show_dry_run(ctx: click.Context, method: str, path: str,
                 params: dict | None, body: Any = None,
                 file_: str | None = None) -> None:
    """Print the request that would have gone out, and send nothing."""
    out_mod.out({
        "dry_run": True,
        **dry_run_payload(resolve_base_url(ctx), method, path, params, body, file_),
    }, project_fields=False)


def run_operation(ctx: click.Context, *, method: str, path: str, query: dict,
                  extra_params: str | None, data: str | None,
                  file_: str | None, output: str | None,
                  dry_run: bool = False, fetch_all: bool = False,
                  risk: str = "free", draftable: str | None = None,
                  assume_yes: bool = False,
                  confirm_token: str | None = None, has_body: bool = False) -> None:
    out_mod.set_json(ctx.obj.get("as_json", False))
    params = _build_params(query, extra_params)
    try:
        body: Any = json.loads(data) if data else None
    except json.JSONDecodeError as e:
        raise click.BadParameter(f"--data is not valid JSON: {e}") from e

    if dry_run:
        show_dry_run(ctx, method, path, params, body=body, file_=file_)
        return

    if risk != "free" or draftable:
        from pland_cli.core import guard

        def _lookup() -> dict:
            if "client" not in ctx.obj:
                from pland_cli.cli import _attach_client
                _attach_client(ctx)
            res = ctx.obj["client"].get(path)
            return res if isinstance(res, dict) else {}

        guard.enforce(method=method, path=path, risk=risk, draftable=draftable,
                      assume_yes=assume_yes, lookup=_lookup if draftable else None,
                      confirm_token=confirm_token)
    elif method != "get":
        from pland_cli.core import guard

        guard.audit({"method": method.upper(), "path": path, "risk": "free",
                     "decision": "auto"})

    if "client" not in ctx.obj:
        from pland_cli.cli import _attach_client
        _attach_client(ctx)
    client = ctx.obj["client"]
    files = (
        {"file": (Path(file_).name, Path(file_).read_bytes())} if file_ else None
    )

    try:
        if method == "get":
            if fetch_all:
                from pland_cli.core.pagination import collect_all
                result = collect_all(client, path, params)
            else:
                result = client.get(path, params=params)
        elif method == "post":
            result = client.post(path, json=body, params=params, files=files)
        elif method == "patch":
            result = client.patch(path, json=body, params=params)
        elif method == "put":
            result = client.put(path, json=body, params=params)
        else:
            result = client.delete(path, params=params, json=body)
    except PlandError as e:
        hint = missing_param_hint(e.detail, query, has_body)
        out_mod.out_err(e.status, e.title, f"{e.detail} — {hint}" if hint else e.detail, e.raw)
        return

    if isinstance(result, bytes):
        if output:
            Path(output).write_bytes(result)
            out_mod.out_ok(f"{len(result)} Bytes → {output}")
        else:
            click.get_binary_stream("stdout").write(result)
    else:
        out_mod.out(result)
