"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("tasks", cls=ResourceGroup, short_help="Tasks (Aufgaben): status, completion, kanban board, task templates.")
def tasks_group():
    """Tasks (Aufgaben): status, completion, kanban board, task templates."""
    pass

@tasks_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--customer", "customer", default=None, help="")
@click.option("--user-ids", "--userIds", "userIds", default=None, help="")
@click.option("--task-by-title-identifier", "--taskByTitleIdentifier", "taskByTitleIdentifier", default=None, help="")
@click.option("--task-assignee", "--taskAssignee", "taskAssignee", default=None, help="")
@click.option("--related-contacts", "--relatedContacts", "relatedContacts", default=None, help="")
@click.option("--related-users", "--relatedUsers", "relatedUsers", default=None, help="")
@click.option("--related-objects", "--relatedObjects", "relatedObjects", default=None, help="")
@click.option("--related-customers", "--relatedCustomers", "relatedCustomers", default=None, help="")
@click.option("--related-assignments", "--relatedAssignments", "relatedAssignments", default=None, help="")
@click.option("--related-invoices", "--relatedInvoices", "relatedInvoices", default=None, help="")
@click.option("--related-equipments", "--relatedEquipments", "relatedEquipments", default=None, help="")
@click.option("--task-status", "--taskStatus", "taskStatus", default=None, help="")
@click.option("--priority", "priority", default=None, help="")
@click.option("--call-id", "--callId", "callId", default=None, help="")
@click.option("--task-tabs", "--taskTabs", "taskTabs", default=None, help="")
@click.option("--task-type", "--taskType", "taskType", default=None, help="")
@click.option("--task-from-recurring-template", "--taskFromRecurringTemplate", "taskFromRecurringTemplate", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_list(ctx, limit, offset, sort, customer, userIds, taskByTitleIdentifier, taskAssignee, relatedContacts, relatedUsers, relatedObjects, relatedCustomers, relatedAssignments, relatedInvoices, relatedEquipments, taskStatus, priority, callId, taskTabs, taskType, taskFromRecurringTemplate, status, fetch_all, extra_params):
    """List tasks

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/tasks/",
        query={"limit": limit, "offset": offset, "sort": sort, "customer": customer, "userIds": userIds, "taskByTitleIdentifier": taskByTitleIdentifier, "taskAssignee": taskAssignee, "relatedContacts": relatedContacts, "relatedUsers": relatedUsers, "relatedObjects": relatedObjects, "relatedCustomers": relatedCustomers, "relatedAssignments": relatedAssignments, "relatedInvoices": relatedInvoices, "relatedEquipments": relatedEquipments, "taskStatus": taskStatus, "priority": priority, "callId": callId, "taskTabs": taskTabs, "taskType": taskType, "taskFromRecurringTemplate": taskFromRecurringTemplate, "status": status}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@tasks_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_create(ctx, data, dry_run, extra_params):
    """Create task

    Body fields (--data JSON): title (string), description (string), priority (any), contactPerson (string), email (string), telephone (string), dueDate (string), taskTypeId (string), assigneeId (string), userIds (array), objectIds (array), customerIds (array), contactIds (array), assignmentIds (array), invoiceIds (array), offerIds (array), equipmentIds (array)

    Full schema: pland schema TaskCreateDto

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@tasks_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_get(ctx, id, extra_params):
    """Get task

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/tasks/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@tasks_group.command("update", short_help="🟡 Update task")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update task

    Body fields (--data JSON): title (string, required), identifierNumber (integer, required), status (any, required), chatId (string), taskStatus (any), taskType (any), taskTypeId (any), taskTemplate (TaskTemplateDto), description (string), contactPerson (string), email (string), telephone (string), assignee (RelatedEntity), dueDate (any), firstStartedAt (any), firstTerminatedAt (any), lastTerminatedAt (any), complaintCreatedAt (any), tags (array), priority (string), related (object), documentIds (array), formTemplateIds (array), formSummaries (array), callId (string), … and 2 more

    Full schema: pland schema Task

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/tasks/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("delete", short_help="🟡 Delete a task")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete a task

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/tasks/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("delete-multiple", short_help="🔴 Delete multiple tasks")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_delete_multiple(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete multiple tasks

    Body fields (--data JSON): ids (array)

    Full schema: pland describe tasks delete-multiple

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/delete",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("resolve", short_help="🟡 Resolve task")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_resolve(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Resolve task

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/" + id + "/resolve",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("complete", short_help="🟡 Complete task")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_complete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Complete task

    Body fields (--data JSON): sendEmail (boolean), emailText (string), recipientEmail (string), archiveOpenForms (boolean)

    Full schema: pland describe tasks complete

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/" + id + "/complete",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("get-forms")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_get_forms(ctx, id, extra_params):
    """Task forms

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/tasks/" + id + "/forms",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@tasks_group.command("load-kanban-data", short_help="🟡 Load tasks for the kanban board")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_load_kanban_data(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Load tasks for the kanban board

    Body fields (--data JSON): columns (any), filters (any), sort (any)

    Full schema: pland describe tasks load-kanban-data

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/kanban",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("list-templates")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter as JSON: a list of general field filters ({key, value, operator, fieldType}).")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_list_templates(ctx, generalFields, fetch_all, extra_params):
    """List task templates

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/tasks/templates/",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@tasks_group.command("create-template")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_create_template(ctx, data, dry_run, extra_params):
    """Create a task template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/templates/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@tasks_group.command("get-template")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_get_template(ctx, id, extra_params):
    """Get a task template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/tasks/templates/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@tasks_group.command("update-template", short_help="🟡 Update a task template")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_update_template(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update a task template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/tasks/templates/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("delete-template", short_help="🟡 Delete a task template")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_delete_template(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete a task template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/tasks/templates/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("generate-from-template", short_help="🟡 Generate tasks from a task template now")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_generate_from_template(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Generate tasks from a task template now

    Body fields (--data JSON): disableNextAutomaticGeneration (boolean)

    Full schema: pland describe tasks generate-from-template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/templates/" + id + "/generate",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("update-status", short_help="🟡 Change the status of a task")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_update_status(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Change the status of a task

    Body fields (--data JSON): status (string)

    Full schema: pland describe tasks update-status

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/tasks/" + id + "/status",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@tasks_group.command("count-new")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_tasks_count_new(ctx, fetch_all, extra_params):
    """Count new tasks

    Source: inferred from the pland dashboard, verified 2026-08-09"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/tasks/countNewEntities",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(tasks_group)
