"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("assignments", cls=ResourceGroup, short_help="Assignments (Aufträge): customer orders with their jobs, prices, recurring invoices and costs.")
def assignments_group():
    """Assignments (Aufträge): customer orders with their jobs, prices, recurring invoices and costs."""
    pass

@assignments_group.command("duplicate")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_duplicate(ctx, data, dry_run, extra_params):
    """Duplicate assignments

    Body fields (--data JSON): ids (array, required), data (object)

    Full schema: pland describe assignments duplicate

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/duplicate",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@assignments_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--type", "type", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--object-ids-by-tag", "--objectIdsByTag", "objectIdsByTag", default=None, help="")
@click.option("--name", "name", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--assignment-billing-types", "--assignmentBillingTypes", "assignmentBillingTypes", default=None, help="")
@click.option("--assignment-search", "--assignmentSearch", "assignmentSearch", default=None, help="")
@click.option("--assignment-billing-type", "--assignmentBillingType", "assignmentBillingType", default=None, help="")
@click.option("--assignment-status", "--assignmentStatus", "assignmentStatus", default=None, help="")
@click.option("--assignments-with-product-ids", "--assignmentsWithProductIds", "assignmentsWithProductIds", default=None, help="")
@click.option("--customer", "customer", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_list(ctx, limit, offset, sort, status, ids, type, objectIds, objectIdsByTag, name, activityTypeId, assignmentBillingTypes, assignmentSearch, assignmentBillingType, assignmentStatus, assignmentsWithProductIds, customer, generalField, fetch_all, extra_params):
    """List assignments

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/",
        query={"limit": limit, "offset": offset, "sort": sort, "status": status, "ids": ids, "type": type, "objectIds": objectIds, "objectIdsByTag": objectIdsByTag, "name": name, "activityTypeId": activityTypeId, "assignmentBillingTypes": assignmentBillingTypes, "assignmentSearch": assignmentSearch, "assignmentBillingType": assignmentBillingType, "assignmentStatus": assignmentStatus, "assignmentsWithProductIds": assignmentsWithProductIds, "customer": customer, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_create(ctx, data, dry_run, extra_params):
    """Create an assignment

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@assignments_group.command("get-last-number")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_last_number(ctx, fetch_all, extra_params):
    """Get last assignment number

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/lastNumber",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("get-distinct-field-values")
@click.option("--field-key", "--fieldKey", "fieldKey", required=True, help="Field name to get distinct values for")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--type", "type", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--object-ids-by-tag", "--objectIdsByTag", "objectIdsByTag", default=None, help="")
@click.option("--name", "name", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--assignment-billing-types", "--assignmentBillingTypes", "assignmentBillingTypes", default=None, help="")
@click.option("--assignment-search", "--assignmentSearch", "assignmentSearch", default=None, help="")
@click.option("--assignment-billing-type", "--assignmentBillingType", "assignmentBillingType", default=None, help="")
@click.option("--assignment-status", "--assignmentStatus", "assignmentStatus", default=None, help="")
@click.option("--assignments-with-product-ids", "--assignmentsWithProductIds", "assignmentsWithProductIds", default=None, help="")
@click.option("--customer", "customer", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_distinct_field_values(ctx, fieldKey, status, ids, type, objectIds, objectIdsByTag, name, activityTypeId, assignmentBillingTypes, assignmentSearch, assignmentBillingType, assignmentStatus, assignmentsWithProductIds, customer, generalField, fetch_all, extra_params):
    """Get distinct field values

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/distinctValues",
        query={"fieldKey": fieldKey, "status": status, "ids": ids, "type": type, "objectIds": objectIds, "objectIdsByTag": objectIdsByTag, "name": name, "activityTypeId": activityTypeId, "assignmentBillingTypes": assignmentBillingTypes, "assignmentSearch": assignmentSearch, "assignmentBillingType": assignmentBillingType, "assignmentStatus": assignmentStatus, "assignmentsWithProductIds": assignmentsWithProductIds, "customer": customer, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("count-with-filter")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--type", "type", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--object-ids-by-tag", "--objectIdsByTag", "objectIdsByTag", default=None, help="")
@click.option("--name", "name", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--assignment-billing-types", "--assignmentBillingTypes", "assignmentBillingTypes", default=None, help="")
@click.option("--assignment-search", "--assignmentSearch", "assignmentSearch", default=None, help="")
@click.option("--assignment-billing-type", "--assignmentBillingType", "assignmentBillingType", default=None, help="")
@click.option("--assignment-status", "--assignmentStatus", "assignmentStatus", default=None, help="")
@click.option("--assignments-with-product-ids", "--assignmentsWithProductIds", "assignmentsWithProductIds", default=None, help="")
@click.option("--customer", "customer", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_count_with_filter(ctx, status, ids, type, objectIds, objectIdsByTag, name, activityTypeId, assignmentBillingTypes, assignmentSearch, assignmentBillingType, assignmentStatus, assignmentsWithProductIds, customer, generalField, fetch_all, extra_params):
    """Count assignments with filter

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/count",
        query={"status": status, "ids": ids, "type": type, "objectIds": objectIds, "objectIdsByTag": objectIdsByTag, "name": name, "activityTypeId": activityTypeId, "assignmentBillingTypes": assignmentBillingTypes, "assignmentSearch": assignmentSearch, "assignmentBillingType": assignmentBillingType, "assignmentStatus": assignmentStatus, "assignmentsWithProductIds": assignmentsWithProductIds, "customer": customer, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("update-many", short_help="🟡 Update multiple assignments")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_update_many(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update multiple assignments

    Body fields (--data JSON): ids (array, required), data (Assignment, required), unset (array)

    Full schema: pland describe assignments update-many

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/assignments/many",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("view")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_view(ctx, id, extra_params):
    """Get assignment by ID

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("delete", short_help="🟡 Delete assignment")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete assignment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/assignments/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("update", short_help="🟡 Update assignment")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update assignment

    Body fields (--data JSON): chatId (string), objectId (string), customerId (string), title (string), iCalendar (ICalendarStruct), material (array), activityTypeId (string), comment (string), documentIds (array), billing (AssignmentBilling), quota (AssignmentQuota), autoGenerateInvoiceError (object), costUnit (string), jobChatId (string), useUserPayTypeOnly (boolean), linkedCache (array)

    Full schema: pland schema Assignment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/assignments/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("get-or-create-chat")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_or_create_chat(ctx, id, data, dry_run, extra_params):
    """Get or create assignment chat

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/" + id + "/chat",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@assignments_group.command("set-end-date", short_help="🔴 Set assignment and jobs end date")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_set_end_date(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Set assignment and jobs end date

    Body fields (--data JSON): endDate (string, required)

    Full schema: pland describe assignments set-end-date

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/" + id + "/setEndDateForAssignmentAndAllJobsOnAssignment",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("get-user")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_user(ctx, id, extra_params):
    """Get user assignments

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "/assignments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("generate-recurring-invoices", short_help="🟡 Generate recurring invoices (Debug)")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_generate_recurring_invoices(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Generate recurring invoices (Debug)

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/generateRecurringInvoices",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("create-invoices-for", short_help="🟡 Create invoices for assignments")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_create_invoices_for(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create invoices for assignments

    Body fields (--data JSON): assignmentIds (array, required), timeFrame (object, required)

    Full schema: pland describe assignments create-invoices-for

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/createInvoices",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("create-service-reports-for", short_help="🟡 Create service reports for assignments")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_create_service_reports_for(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create service reports for assignments

    Body fields (--data JSON): assignmentIds (array, required), timeFrame (object, required)

    Full schema: pland describe assignments create-service-reports-for

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/createServiceReports",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("realize-dynamic-positions", short_help="🟡 Realize dynamic positions")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_realize_dynamic_positions(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Realize dynamic positions

    Body fields (--data JSON): positions (array, required), timeFrame (object)

    Full schema: pland describe assignments realize-dynamic-positions

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/" + id + "/realizeDynamicPositions",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("get-partial-invoices-for")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_partial_invoices_for(ctx, id, extra_params):
    """Get partial invoices for assignment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/" + id + "/partialInvoices",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@assignments_group.command("get-next-invoice-date-preview")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_next_invoice_date_preview(ctx, data, dry_run, extra_params):
    """Preview next invoice dates

    Body fields (--data JSON): billing (object, required), assignmentId (string)

    Full schema: pland describe assignments get-next-invoice-date-preview

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/nextInvoiceDatePreview",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@assignments_group.command("calculate-capacities")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_calculate_capacities(ctx, data, dry_run, extra_params):
    """Calculate assignment capacities

    Body fields (--data JSON): assignmentIds (array, required), date (integer, required)

    Full schema: pland describe assignments calculate-capacities

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/capacities",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@assignments_group.command("calculate-covers")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_calculate_covers(ctx, data, dry_run, extra_params):
    """Calculate assignment coverage

    Body fields (--data JSON): assignmentIds (array, required), timeFrame (object, required)

    Full schema: pland describe assignments calculate-covers

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/calculateAssignmentCovers",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@assignments_group.command("update-product-prices", short_help="🟡 Update product prices")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_update_product_prices(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update product prices

    Body fields (--data JSON): productPriceUpdates (array)

    Full schema: pland describe assignments update-product-prices

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/assignments/updateProductPrices",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("get-costs", short_help="🟡 Get cost figures of assignments in a time frame")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_costs(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Get cost figures of assignments in a time frame

    Body fields (--data JSON): after (any), knownAssignmentIds (array), timeFrame (any)

    Full schema: pland describe assignments get-costs

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/costs",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("get-cost-details", short_help="🟡 Get the cost breakdown of one assignment")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_get_cost_details(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Get the cost breakdown of one assignment

    Body fields (--data JSON): assignmentId (string), timeFrame (any)

    Full schema: pland describe assignments get-cost-details

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/costs/details",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@assignments_group.command("recheck-einvoice-preview", short_help="🟡 Check an assignment's invoice data against the e-invoice rules")
@click.argument("ASSIGNMENTID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_assignments_recheck_einvoice_preview(ctx, assignmentid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Check an assignment's invoice data against the e-invoice rules

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/assignments/" + assignmentid + "/eInvoicePreview",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

def register(root):
    root.add_command(assignments_group)
