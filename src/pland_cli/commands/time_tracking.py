"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("time-tracking", cls=ResourceGroup, short_help="Time tracking (Zeiterfassung): start, stop, entries per user or job, approval state.")
def time_tracking_group():
    """Time tracking (Zeiterfassung): start, stop, entries per user or job, approval state."""
    pass

@time_tracking_group.command("start-for-job")
@click.argument("JOBID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_start_for_job(ctx, jobid, data, dry_run, extra_params):
    """Start time tracking for a job

    Body fields (--data JSON): latitude (number), longitude (number), trackingJobDate (integer)

    Full schema: pland describe time-tracking start-for-job

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/start/" + jobid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@time_tracking_group.command("start-simple")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_start_simple(ctx, data, dry_run, extra_params):
    """Start simple time tracking

    Body fields (--data JSON): objectId (string), latitude (number), longitude (number)

    Full schema: pland describe time-tracking start-simple

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/start",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@time_tracking_group.command("stop")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_stop(ctx, data, dry_run, extra_params):
    """Stop active time tracking

    Body fields (--data JSON): latitude (number), longitude (number), timeEnd (integer), break (integer), reason (string)

    Full schema: pland describe time-tracking stop

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/stop",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@time_tracking_group.command("get-active")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_get_active(ctx, fetch_all, extra_params):
    """Get active time tracking status

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/timetracking/",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@time_tracking_group.command("filter")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of entries to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of entries to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--user-id", "--userId", "userId", default=None, help="")
@click.option("--from", "from_", default=None, type=Timestamp(), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--object-id", "--objectId", "objectId", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--time-tracking-not-approved", "--timeTrackingNotApproved", "timeTrackingNotApproved", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_filter(ctx, limit, offset, sort, userId, from_, to, objectId, activityTypeId, status, timeTrackingNotApproved, fetch_all, extra_params):
    """Filter time tracking entries

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/timetracking/list",
        query={"limit": limit, "offset": offset, "sort": sort, "userId": userId, "from": from_, "to": to, "objectId": objectId, "activityTypeId": activityTypeId, "status": status, "timeTrackingNotApproved": timeTrackingNotApproved}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@time_tracking_group.command("list-from-user")
@click.argument("USERID")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start timestamp (UTC) for the time range to query Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End timestamp (UTC) for the time range to query Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--include-for-tracking-date", "--includeForTrackingDate", "includeForTrackingDate", default=None, type=bool, help="Whether to include entries filtered by tracking date instead of time start")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_list_from_user(ctx, userid, from_, to, includeForTrackingDate, extra_params):
    """Get time tracking entries for a user

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + userid + "/timeTrackings",
        query={"from": from_, "to": to, "includeForTrackingDate": includeForTrackingDate}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@time_tracking_group.command("sync-offline")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_sync_offline(ctx, data, dry_run, extra_params):
    """Sync single offline time tracking

    Body fields (--data JSON): timeStart (integer, required), timeEnd (integer, required), break (integer, required), jobId (string), reason (string), drivingTime (object)

    Full schema: pland describe time-tracking sync-offline

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/sync",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@time_tracking_group.command("cancel", short_help="🔴 Cancel time tracking entry")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_cancel(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Cancel time tracking entry

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/" + id + "/cancel",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@time_tracking_group.command("un-cancel", short_help="🔴 Restore cancelled time tracking entry")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_un_cancel(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Restore cancelled time tracking entry

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/" + id + "/unCancel",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@time_tracking_group.command("add-manually")
@click.argument("JOBID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_add_manually(ctx, jobid, data, dry_run, extra_params):
    """Add time tracking manually (deprecated)

    Body fields (--data JSON): trackingJobDate (integer, required), timeStart (integer, required), timeEnd (integer, required), reason (string), break (integer), drivingTime (object)

    Full schema: pland describe time-tracking add-manually

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/timetracking/add/" + jobid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@time_tracking_group.command("get-not-approved-stamps")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of entries to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of entries to skip for pagination")
@click.option("--filter-user", "--FilterUser", "FilterUser", default=None, help="Filter by user ID")
@click.option("--filter-from", "--FilterFrom", "FilterFrom", default=None, type=Timestamp(), help="Filter entries from this date (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--filter-to", "--FilterTo", "FilterTo", default=None, type=Timestamp(upper=True), help="Filter entries until this date (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--filter-object", "--FilterObject", "FilterObject", default=None, help="Filter by object ID")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_get_not_approved_stamps(ctx, limit, offset, FilterUser, FilterFrom, FilterTo, FilterObject, fetch_all, extra_params):
    """Get not approved time tracking entries

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/timetracking/notApproved",
        query={"limit": limit, "offset": offset, "FilterUser": FilterUser, "FilterFrom": FilterFrom, "FilterTo": FilterTo, "FilterObject": FilterObject}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@time_tracking_group.command("can-be-approved-by-target")
@click.argument("ID")
@click.option("--time-to-add", "--timeToAdd", "timeToAdd", default=None, type=int, help="Additional time to add for approval check (in minutes)")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_can_be_approved_by_target(ctx, id, timeToAdd, extra_params):
    """Check if time tracking can be approved by target time

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/timetracking/" + id + "/canBeApprovedByTargetTime",
        query={"timeToAdd": timeToAdd}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@time_tracking_group.command("get-timesheet")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_get_timesheet(ctx, id, extra_params):
    """Get a time tracking entry

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/timetracking/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@time_tracking_group.command("count-new")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_time_tracking_count_new(ctx, fetch_all, extra_params):
    """Count new time trackings

    Source: inferred from the pland dashboard, verified 2026-08-09"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/timetracking/countNewEntities",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(time_tracking_group)
