from __future__ import annotations

import importlib
import pkgutil
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Any

import click
from click_repl import repl as _click_repl

import pland_cli.commands as commands_pkg
from pland_cli import __version__
from pland_cli.aliases import RootGroup
from pland_cli.core.client import PlandAuthError, PlandClient
from pland_cli.core.config import resolve_config
from pland_cli.utils import output as out_mod


def _start_repl(ctx: click.Context) -> None:
    click.echo("◆ pland REPL — 'help' for commands, 'quit' to exit")
    _click_repl(ctx)


@click.command("repl")
@click.pass_context
def repl_cmd(ctx: click.Context) -> None:
    """Start the interactive REPL.

    Global options go before repl: pland --profile beta repl
    """
    _start_repl(ctx.parent or ctx)


def _attach_client(ctx: click.Context) -> None:
    """Lazily place the PlandClient in ctx.obj; exit code 3 when no key is set.

    Called by run_operation (and by commands when needed), NOT by cli.py itself,
    so that key-free commands (schema/describe/auth status/--help) run without
    an API key. Callers have already set the output mode from ctx.obj.
    """
    if ctx.obj.get("client"):
        return
    try:
        cfg = resolve_config(profile=ctx.obj.get("profile"))
    except ValueError as e:
        out_mod.out_fail(str(e), 2)
    try:
        ctx.obj["client"] = PlandClient(cfg)
    except PlandAuthError as e:
        out_mod.out_fail(str(e), 3)


def _stdout_is_tty() -> bool:
    return sys.stdout.isatty()


@contextmanager
def _click_errors_as_json(enabled: bool) -> Iterator[None]:
    """Report Click's own errors (usage, bad parameter) as JSON, same exit code."""
    try:
        yield
    except click.ClickException as e:
        if not enabled:
            raise
        hint = ""
        if isinstance(e, click.UsageError) and e.ctx is not None:
            hint = f"Try '{e.ctx.command_path} {e.ctx.help_option_names[0]}' for help."
        out_mod.set_json(True)
        out_mod.out_fail(e.format_message(), e.exit_code, hint)


class _RootGroup(RootGroup):
    """The root group, with hidden aliases; in JSON mode Click's own errors come out as JSON too.

    A usage error can fire before main's callback runs, or stop parsing before
    a late --json is reached, so the mode is read from the raw args.
    """

    def make_context(self, info_name: str | None, args: list[str],
                     parent: click.Context | None = None, **extra: Any) -> click.Context:
        json_errors = "--json" in args or not _stdout_is_tty()
        with _click_errors_as_json(json_errors):
            ctx = super().make_context(info_name, args, parent, **extra)
        ctx.meta["json_errors"] = json_errors
        return ctx

    def invoke(self, ctx: click.Context) -> Any:
        with _click_errors_as_json(ctx.meta.get("json_errors", False)):
            return super().invoke(ctx)


@click.group(cls=_RootGroup, invoke_without_command=True)
@click.option("--json", "as_json", is_flag=True,
              help="Machine-readable JSON output (default when stdout is not a terminal).")
@click.option("--profile", default=None, help="API-Profil: prod | beta | local.")
@click.option("--fields", default=None,
              help="Keep only these comma-separated fields of the response, dotted for nested "
                   "(_id,general.name); a list keeps them per item.")
@click.version_option(__version__, "--version")
@click.pass_context
def main(ctx: click.Context, as_json: bool, profile: str | None, fields: str | None) -> None:
    """pland — CLI for the pland.app API."""
    ctx.ensure_object(dict)
    ctx.obj["as_json"] = as_json or not _stdout_is_tty()
    ctx.obj["profile"] = profile
    # runs on every REPL line, so a late --fields from the line before is reset
    out_mod.set_fields(fields)
    # The REPL re-runs main per line on the same obj, and a late --profile can
    # change the target per line: a cached client must not outlive its line.
    ctx.obj.pop("client", None)
    if ctx.invoked_subcommand is None:
        _start_repl(ctx)


def _register_generated() -> None:
    for m in pkgutil.iter_modules(commands_pkg.__path__):
        mod = importlib.import_module(f"pland_cli.commands.{m.name}")
        mod.register(main)


def _apply_enrichments() -> None:
    from pland_cli.enrichment.registry import (
        apply_enrichment,
        load_enrichments,
        validate_overrides,
    )

    load_enrichments()
    for name, cmd in main.commands.items():
        if isinstance(cmd, click.Group):
            apply_enrichment(name, cmd)
    validate_overrides(main)


def _store_on_root(key: str) -> Callable[[click.Context, click.Parameter, Any], None]:
    def callback(ctx: click.Context, _param: click.Parameter, value: Any) -> None:
        # an absent late option must not undo what main or an early option set
        if value:
            ctx.find_root().obj[key] = value
    return callback


def _set_late_fields(_ctx: click.Context, _param: click.Parameter, value: str | None) -> None:
    # an absent late --fields must not undo the root's
    if value:
        out_mod.set_fields(value)


def _add_global_options(root: click.Group, extra: list[click.Option] | None = None) -> None:
    """Accept the root's options after the subcommand too, where agents tend to put them.

    The same hidden Option objects go onto every leaf, so patching ~1,000
    commands stays a list append each. A leaf that already has an option with
    the same flag (auth set-key's own --profile) keeps its own. Every option
    must have expose_value=False and act through its callback: an exposed value
    would reach each leaf's function as a keyword it does not accept.
    """
    options = [
        click.Option(["--json"], is_flag=True, hidden=True, expose_value=False,
                     callback=_store_on_root("as_json")),
        click.Option(["--profile"], hidden=True, expose_value=False,
                     callback=_store_on_root("profile")),
        *(extra or []),
    ]
    exposed = [o.name for o in options if o.expose_value]
    assert not exposed, f"global leaf options need expose_value=False: {exposed}"
    pending = list(root.commands.values())
    while pending:
        cmd = pending.pop()
        if isinstance(cmd, click.Group):
            pending.extend(cmd.commands.values())
            continue
        if cmd is repl_cmd:
            # click_repl re-runs main with the startup params on every line, so a
            # late option here would be dropped silently: `pland --profile beta repl`
            continue
        taken = {flag for p in cmd.params for flag in p.opts}
        cmd.params.extend(o for o in options if taken.isdisjoint(o.opts))


@click.group("batch")
def batch_group() -> None:
    """Run many operations from one file behind a single risk gate."""


_register_generated()
# Must precede _apply_enrichments(): @enrich("batch", "run") needs the group to
# exist, and validate_overrides() aborts on an enrichment without one.
main.add_command(batch_group)
_apply_enrichments()

from pland_cli.meta import register_meta  # noqa: E402

register_meta(main)

from pland_cli.auth import register_auth  # noqa: E402

register_auth(main)

from pland_cli.skill_install import register_skill  # noqa: E402

register_skill(main)

main.add_command(repl_cmd)
# Last: every leaf must already be registered.
_add_global_options(main, extra=[
    click.Option(["--fields"], hidden=True, expose_value=False, callback=_set_late_fields),
])


if __name__ == "__main__":
    main()
