"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("implementation", cls=ResourceGroup, short_help="Onboarding progress (Einführung) of all users: invited, logged in, assigned to jobs.")
def implementation_group():
    """Onboarding progress (Einführung) of all users: invited, logged in, assigned to jobs."""
    pass

@implementation_group.command("get-progress")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of users to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of users to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--user-name", "--userName", "userName", default=None, help="")
@click.option("--employment", "employment", default=None, help="")
@click.option("--department", "department", default=None, help="")
@click.option("--tags", "tags", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_implementation_get_progress(ctx, limit, offset, sort, userName, employment, department, tags, fetch_all, extra_params):
    """Get user implementation progress

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/implementation/",
        query={"limit": limit, "offset": offset, "sort": sort, "userName": userName, "employment": employment, "department": department, "tags": tags}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(implementation_group)
