"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("jobs", cls=ResourceGroup, short_help="Jobs (Einsätze): scheduled work per employee and object, calendar, open jobs, target times.")
def jobs_group():
    """Jobs (Einsätze): scheduled work per employee and object, calendar, open jobs, target times."""
    pass

@jobs_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--job-template-id", "--jobTemplateId", "jobTemplateId", default=None, help="")
@click.option("--original-id", "--originalId", "originalId", default=None, help="")
@click.option("--absence-id", "--absenceId", "absenceId", default=None, help="")
@click.option("--not-accepted", "--notAccepted", "notAccepted", default=None, help="")
@click.option("--object-id", "--objectId", "objectId", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--team-id", "--teamId", "teamId", default=None, help="")
@click.option("--user-ids", "--userIds", "userIds", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--currently-working", "--currentlyWorking", "currentlyWorking", default=None, type=bool, help="")
@click.option("--live-jobs", "--liveJobs", "liveJobs", default=None, type=bool, help="")
@click.option("--assignment-ids", "--assignmentIds", "assignmentIds", default=None, help="")
@click.option("--tags", "tags", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_list(ctx, limit, offset, sort, status, ids, jobTemplateId, originalId, absenceId, notAccepted, objectId, objectIds, teamId, userIds, activityTypeId, currentlyWorking, liveJobs, assignmentIds, tags, fetch_all, extra_params):
    """List all jobs

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/",
        query={"limit": limit, "offset": offset, "sort": sort, "status": status, "ids": ids, "jobTemplateId": jobTemplateId, "originalId": originalId, "absenceId": absenceId, "notAccepted": notAccepted, "objectId": objectId, "objectIds": objectIds, "teamId": teamId, "userIds": userIds, "activityTypeId": activityTypeId, "currentlyWorking": currentlyWorking, "liveJobs": liveJobs, "assignmentIds": assignmentIds, "tags": tags}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("list-by-assignment")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_list_by_assignment(ctx, id, extra_params):
    """List jobs by assignment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/assignments/" + id + "/jobs",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("list-for-user")
@click.argument("USERID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_list_for_user(ctx, userid, extra_params):
    """List jobs for user

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + userid + "/jobs",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("check-user-capacity")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_check_user_capacity(ctx, data, dry_run, extra_params):
    """Check user job capacity

    Body fields (--data JSON): userIds (array, required), job (Job, required)

    Full schema: pland describe jobs check-user-capacity

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/checkCapacity",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("list-for-object")
@click.argument("OBJECTID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_list_for_object(ctx, objectid, extra_params):
    """List jobs for object

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/objects/" + objectid + "/jobs",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_create(ctx, data, dry_run, extra_params):
    """Create a job

    Body fields (--data JSON): chatId (string), assignmentId (any), targetTime (number), from (any), to (any), userId (string), wrapperId (string), absenceId (string), iCalendar (ICalendarStruct), assignment (Assignment), masterJobId (any), timeTrackings (array), salaries (array), splitId (any), acceptedStatus (string), jobComment (string), teamId (any), activityType (ActivityType), exceptionJobId (any), title (string), requiredDrivingTime (integer), requiredBreakTime (integer), started (array), absences (array), documentIds (array), … and 1 more

    Full schema: pland schema Job

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/v2",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("view")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_view(ctx, id, extra_params):
    """Get job by ID

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("delete", short_help="🟡 Delete a job")
@click.argument("ID")
@click.option("--split-date", "--splitDate", "splitDate", required=True, help="Split date for deletion")
@click.option("--type", "type", required=True, help="Delete type")
@click.option("--team-id", "--teamId", "teamId", default=None, help="Team ID (optional, for team job deletion)")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_delete(ctx, id, splitDate, type, teamId, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete a job

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/jobs/" + id + "",
        query={"splitDate": splitDate, "type": type, "teamId": teamId}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@jobs_group.command("patch-old", short_help="🟡 Update a job (legacy)")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_patch_old(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update a job (legacy)

    Body fields (--data JSON): chatId (string), assignmentId (any), targetTime (number), from (any), to (any), userId (string), wrapperId (string), absenceId (string), iCalendar (ICalendarStruct), assignment (Assignment), masterJobId (any), timeTrackings (array), salaries (array), splitId (any), acceptedStatus (string), jobComment (string), teamId (any), activityType (ActivityType), exceptionJobId (any), title (string), requiredDrivingTime (integer), requiredBreakTime (integer), started (array), absences (array), documentIds (array), … and 1 more

    Full schema: pland schema Job

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/jobs/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@jobs_group.command("patch", short_help="🟡 Update a job")
@click.argument("ID")
@click.option("--update-team", "--updateTeam", "updateTeam", default=None, type=click.Choice(["true", "false"]), help="Apply the update to all jobs of the team")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_patch(ctx, id, updateTeam, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update a job

    Body fields (--data JSON): job (any, required), userIds (array), type (string), splitDate (integer), exDate (integer), changedFrom (integer), changedTo (integer), unset (array)

    Full schema: pland describe jobs patch

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/jobs/" + id + "/v2",
        query={"updateTeam": updateTeam}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@jobs_group.command("load-resources-and-calendar-data")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_load_resources_and_calendar_data(ctx, data, dry_run, extra_params):
    """Load resources and calendar data

    Body fields (--data JSON): resourceType (string, required), resourceFilter (object, required), from (string, required), to (string, required), jobFilter (object, required), additionalJobLoadingResourceIds (array), loadUnassignedJobs (boolean)

    Full schema: pland describe jobs load-resources-and-calendar-data

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/loadResourcesAndCalendarData",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("load-calendar-data")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_load_calendar_data(ctx, data, dry_run, extra_params):
    """Load calendar data

    Body fields (--data JSON): from (string, required), to (string, required), jobFilters (object), absenceFilters (object), includeUsersInResponse (boolean)

    Full schema: pland describe jobs load-calendar-data

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/loadCalendarData",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("in-time-frame")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_in_time_frame(ctx, data, dry_run, extra_params):
    """Get jobs in a specific time frame

    Body fields (--data JSON): from (string, required), to (string, required), includeUsersInResponse (boolean), filters (array)

    Full schema: pland describe jobs in-time-frame

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/jobsInTimeFrame",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("change-accepted-status", short_help="🟡 Change job accepted status")
@click.argument("ID")
@click.argument("TYPE")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_change_accepted_status(ctx, id, type, data, dry_run, assume_yes, confirm_token, extra_params):
    """Change job accepted status

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/jobs/" + id + "/status/" + type + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@jobs_group.command("mark-as-started")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_mark_as_started(ctx, id, data, dry_run, extra_params):
    """Mark job as started

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/" + id + "/started",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("get-open")
@click.option("--from", "from_", required=True, help="Start of the time frame")
@click.option("--to", "to", required=True, help="End of the time frame")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_open(ctx, from_, to, fetch_all, extra_params):
    """Get open jobs

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/notAssigned",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("get-status-list-for")
@click.argument("ID")
@click.option("--tracking-job-date", "--trackingJobDate", "trackingJobDate", required=True, help="")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_status_list_for(ctx, id, trackingJobDate, extra_params):
    """Get job status list

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/" + id + "/statusList",
        query={"trackingJobDate": trackingJobDate}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("get-status-list-for-object")
@click.argument("OBJECTID")
@click.option("--from", "from_", required=True, help="Start of the time frame")
@click.option("--to", "to", required=True, help="End of the time frame")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_status_list_for_object(ctx, objectid, from_, to, extra_params):
    """Get job status list for object

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/objects/" + objectid + "/statusList",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("calculate-target-times-and-allowed-times-for-user-ids")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_calculate_target_times_and_allowed_times_for_user_ids(ctx, data, dry_run, extra_params):
    """Calculate user target and allowed times

    Body fields (--data JSON): userIds (array, required), date (string, required)

    Full schema: pland describe jobs calculate-target-times-and-allowed-times-for-user-ids

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/userCapacities",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("get-time-tracking-for")
@click.argument("ID")
@click.option("--date", "date", required=True, type=int, help="")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_time_tracking_for(ctx, id, date, extra_params):
    """Get time tracking entries for a job

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/" + id + "/timeTrackings",
        query={"date": date}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("get-contract-time", short_help="🟡 Get the contractual working time of employees")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_contract_time(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Get the contractual working time of employees

    Body fields (--data JSON): timeFrame (any), userIds (array)

    Full schema: pland describe jobs get-contract-time

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/jobs/contractTime",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@jobs_group.command("get-notification-mute")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_notification_mute(ctx, fetch_all, extra_params):
    """Check whether job notifications are paused

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/notification-mute",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@jobs_group.command("set-notification-mute")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_set_notification_mute(ctx, data, dry_run, extra_params):
    """Pause or resume job notifications

    Body fields (--data JSON): muted (boolean)

    Full schema: pland describe jobs set-notification-mute

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='put', path="/jobs/notification-mute",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@jobs_group.command("get-overview")
@click.option("--date", "date", default=None, type=Timestamp(), help="Day to show (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on any field (GeneralFieldFilter, as used by the list routes)")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_jobs_get_overview(ctx, date, generalFields, fetch_all, extra_params):
    """Get the job overview of a day

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/jobs/overview",
        query={"date": date, "generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(jobs_group)
