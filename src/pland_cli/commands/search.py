"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("search", cls=ResourceGroup, short_help="Global search across all record types.")
def search_group():
    """Global search across all record types."""
    pass

@search_group.command("perform-global")
@click.option("--search-term", "--searchTerm", "searchTerm", required=True, help="The term to search for")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_search_perform_global(ctx, searchTerm, fetch_all, extra_params):
    """Perform Global Search

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/search/",
        query={"searchTerm": searchTerm}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(search_group)
