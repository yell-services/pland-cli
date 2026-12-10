"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("material-orders", cls=ResourceGroup, short_help="Material orders (Materialbestellungen; API path orders): items, budget, PDF, mark as finished.")
def material_orders_group():
    """Material orders (Materialbestellungen; API path orders): items, budget, PDF, mark as finished."""
    pass

@material_orders_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="")
@click.option("--offset", "offset", default=None, type=int, help="")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_list(ctx, limit, offset, sort, fetch_all, extra_params):
    """List all orders

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/orders/",
        query={"limit": limit, "offset": offset, "sort": sort}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@material_orders_group.command("count")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--object-id", "--objectId", "objectId", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--object-managers", "--objectManagers", "objectManagers", default=None, help="")
@click.option("--object-name", "--objectName", "objectName", default=None, help="")
@click.option("--order-status", "--orderStatus", "orderStatus", default=None, help="Allowed: all, open, faktured, finished.")
@click.option("--from", "from_", default=None, type=Timestamp(), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--customer-ids", "--customerIds", "customerIds", default=None, help="")
@click.option("--search-orders", "--searchOrders", "searchOrders", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_count(ctx, status, ids, objectId, objectIds, objectManagers, objectName, orderStatus, from_, to, customerIds, searchOrders, fetch_all, extra_params):
    """Count orders

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/orders/count",
        query={"status": status, "ids": ids, "objectId": objectId, "objectIds": objectIds, "objectManagers": objectManagers, "objectName": objectName, "orderStatus": orderStatus, "from": from_, "to": to, "customerIds": customerIds, "searchOrders": searchOrders}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@material_orders_group.command("count-new")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_count_new(ctx, fetch_all, extra_params):
    """Count new orders

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/orders/countNewEntities",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@material_orders_group.command("get-distinct-values")
@click.option("--field-key", "--fieldKey", "fieldKey", required=True, help="Field name to get distinct values for")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_get_distinct_values(ctx, fieldKey, fetch_all, extra_params):
    """Get distinct values for orders

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/orders/distinctValues",
        query={"fieldKey": fieldKey}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@material_orders_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_get(ctx, id, extra_params):
    """Get order by ID

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/orders/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@material_orders_group.command("delete", short_help="🟡 Delete order")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete order

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/orders/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@material_orders_group.command("update", short_help="🟡 Update order")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update order

    Body fields (--data JSON): chatId (string), items (array), customOrder (boolean), comment (string), orderReferenceId (string), costUnit (string), userId (string), objectId (string), completed (boolean), approvedBy (string), objectManagerId (string), invoiceId (string)

    Full schema: pland schema MaterialOrder

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/orders/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@material_orders_group.command("get-or-create-chat")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_get_or_create_chat(ctx, id, data, dry_run, extra_params):
    """Get/create material order chat

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/orders/" + id + "/chat",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@material_orders_group.command("remove-item", short_help="🟡 Remove order item")
@click.argument("ID")
@click.argument("TYPE")
@click.argument("ORDERITEMID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_remove_item(ctx, id, type, orderitemid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Remove order item

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/orders/" + id + "/" + type + "/" + orderitemid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@material_orders_group.command("change-budget", short_help="🟡 Change order items budget or adds article if missing")
@click.argument("ID")
@click.argument("ARTICLEID")
@click.argument("BUDGET")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_change_budget(ctx, id, articleid, budget, data, dry_run, assume_yes, confirm_token, extra_params):
    """Change order items budget or adds article if missing

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/orders/" + id + "/" + articleid + "/" + budget + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@material_orders_group.command("get-pdf")
@click.argument("ID")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_get_pdf(ctx, id, output, extra_params):
    """Generate order PDF

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/orders/" + id + "/pdf",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=output, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@material_orders_group.command("set-finished", short_help="🟡 Mark a material order as finished")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_material_orders_set_finished(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Mark a material order as finished

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/orders/" + id + "/finish",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

def register(root):
    root.add_command(material_orders_group)
