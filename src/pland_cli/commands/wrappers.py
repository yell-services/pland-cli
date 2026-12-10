"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click


@click.group("wrappers")
def wrappers_group():
    """wrappers-Operationen."""
    pass

@wrappers_group.command("list")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter as JSON: a list of general field filters ({key, value, operator, fieldType}).")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_list(ctx, generalFields, fetch_all, extra_params):
    """List tours"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/wrappers/",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None,
    )

@wrappers_group.command("check-capacity")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_check_capacity(ctx, data, dry_run, extra_params):
    """Check employee capacity for a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/checkCapacity",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None,
    )

@wrappers_group.command("create-from-template", short_help="🟡 Create a tour from a tour template")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_create_from_template(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create a tour from a tour template"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/fromTemplate",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("reschedule", short_help="🟡 Reschedule tours")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_reschedule(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Reschedule tours"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/reschedule",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_get(ctx, id, extra_params):
    """Get a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/wrappers/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None,
    )

@wrappers_group.command("update", short_help="🟡 Update a tour")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/wrappers/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("delete", short_help="🟡 Delete a tour")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/wrappers/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("detach-job", short_help="🟡 Detach a job from a tour")
@click.argument("ID")
@click.argument("DETACHID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_detach_job(ctx, id, detachid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Detach a job from a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/" + id + "/detach/" + detachid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("dissolve", short_help="🟡 Dissolve a tour")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_dissolve(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Dissolve a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/" + id + "/dissolve",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("duplicate")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_duplicate(ctx, id, data, dry_run, extra_params):
    """Duplicate a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/" + id + "/duplicate",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None,
    )

@wrappers_group.command("update-job-details", short_help="🟡 Update the jobs and route of a tour")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_update_job_details(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update the jobs and route of a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/" + id + "/jobDetails",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("reassign", short_help="🟡 Reassign a tour to another employee")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_reassign(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Reassign a tour to another employee"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/wrappers/" + id + "/reassign",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

@wrappers_group.command("patch-v2", short_help="🟡 Update the schedule of a tour")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_wrappers_patch_v2(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update the schedule of a tour"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/wrappers/" + id + "/v2",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token,
    )

def register(root):
    root.add_command(wrappers_group)
