"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("assets", cls=ResourceGroup, short_help="Secure, time-limited URL for a stored file (asset).")
def assets_group():
    """Secure, time-limited URL for a stored file (asset)."""
    pass

@assets_group.command("redirect-to-secure")
@click.option("--url", "url", required=True, help="Original asset URL to be secured")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assets_redirect_to_secure(ctx, url, fetch_all, extra_params):
    """Get secure asset URL

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assets/redirect",
        query={"url": url}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(assets_group)
