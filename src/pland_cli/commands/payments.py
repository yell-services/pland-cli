"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("payments", cls=ResourceGroup, short_help="Payments (Zahlungseingänge) booked against invoices.")
def payments_group():
    """Payments (Zahlungseingänge) booked against invoices."""
    pass

@payments_group.command("get-by-id")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_payments_get_by_id(ctx, id, extra_params):
    """Get payment details

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/payments/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@payments_group.command("delete", short_help="🟡 Delete payment")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_payments_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete payment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/payments/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@payments_group.command("update", short_help="🟡 Update payment")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_payments_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update payment

    Body fields (--data JSON): amount (number), currency (string), paymentDate (string), paymentMethodId (string), reference (string), bookingAccountNumber (string), bankingTransactionId (string), paymentType (string), automatic (boolean)

    Full schema: pland describe payments update

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/payments/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@payments_group.command("get")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--invoice-ids", "--invoiceIds", "invoiceIds", default=None, help="Filter by invoice IDs (comma-separated)")
@click.option("--payment-date-from", "--paymentDateFrom", "paymentDateFrom", default=None, help="Filter payments from this date (YYYY-MM-DD)")
@click.option("--payment-date-to", "--paymentDateTo", "paymentDateTo", default=None, help="Filter payments to this date (YYYY-MM-DD)")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_payments_get(ctx, limit, offset, sort, invoiceIds, paymentDateFrom, paymentDateTo, fetch_all, extra_params):
    """List payments

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/payments/",
        query={"limit": limit, "offset": offset, "sort": sort, "invoiceIds": invoiceIds, "paymentDateFrom": paymentDateFrom, "paymentDateTo": paymentDateTo}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@payments_group.command("create-invoice", short_help="🟡 Create payment for invoice")
@click.argument("INVOICEID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_payments_create_invoice(ctx, invoiceid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create payment for invoice

    Body fields (--data JSON): amount (number, required), currency (string, required), paymentDate (string, required), nettoAmount (number), reference (string), paymentMethodId (string), paymentMethod (string), bookingAccountNumber (string), bankingTransactionId (string), transactionId (string), invoiceId (string), paymentType (string), automatic (boolean)

    Full schema: pland schema Payment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/payments/invoice/" + invoiceid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

def register(root):
    root.add_command(payments_group)
