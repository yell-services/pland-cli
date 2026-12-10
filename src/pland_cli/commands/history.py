"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("history", cls=ResourceGroup, short_help="Change history of an invoicing document (invoice, credit note, offer).")
def history_group():
    """Change history of an invoicing document (invoice, credit note, offer)."""
    pass

@history_group.command("get")
@click.argument("ID")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on any field (GeneralFieldFilter, as used by the list routes)")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_history_get(ctx, id, generalFields, extra_params):
    """Get the history of an invoicing document

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/history/" + id + "",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(history_group)
