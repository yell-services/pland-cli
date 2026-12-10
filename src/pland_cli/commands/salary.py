"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("salary", cls=ResourceGroup, short_help="Payroll rows (Lohn) per employee and job: hours, wages, release, lock, export.")
def salary_group():
    """Payroll rows (Lohn) per employee and job: hours, wages, release, lock, export."""
    pass

@salary_group.command("list-salaries")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--object-name", "--objectName", "objectName", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--user", "user", default=None, help="")
@click.option("--from", "from_", default=None, type=Timestamp(), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--object", "object", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--objects-by-name", "--objectsByName", "objectsByName", default=None, help="")
@click.option("--from-with-included-tracking-date", "--fromWithIncludedTrackingDate", "fromWithIncludedTrackingDate", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--job-ids", "--jobIds", "jobIds", default=None, help="")
@click.option("--tracking-job-date", "--trackingJobDate", "trackingJobDate", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_list_salaries(ctx, limit, offset, sort, objectName, status, ids, user, from_, to, object, objectIds, objectsByName, fromWithIncludedTrackingDate, activityTypeId, jobIds, trackingJobDate, generalField, fetch_all, extra_params):
    """List Salary

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/salaries/",
        query={"limit": limit, "offset": offset, "sort": sort, "objectName": objectName, "status": status, "ids": ids, "user": user, "from": from_, "to": to, "object": object, "objectIds": objectIds, "objectsByName": objectsByName, "fromWithIncludedTrackingDate": fromWithIncludedTrackingDate, "activityTypeId": activityTypeId, "jobIds": jobIds, "trackingJobDate": trackingJobDate, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@salary_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get(ctx, id, extra_params):
    """Get salary by ID

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/salaries/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@salary_group.command("delete", short_help="🔴 Delete salary")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete salary

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/salaries/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("update", short_help="🔴 Update salary")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update salary

    Body fields (--data JSON): chatId (string), userId (string), timeTrackingId (string), type (string), objectId (string), workingTime (integer), targetTime (integer), reason (string), approvedByUserId (string), updatedByUserId (string), from (string), to (string), break (integer), minBreakTime (integer), absenceId (string), jobId (string), trackingJobDate (string), ignoreDoubleSalaries (boolean), roundedUp (boolean), roundUpSeconds (integer), payType (string), nightWorkingTime (integer), sundayWorkingTime (integer), publicHolidayWorkingTime (integer), surcharges (array), … and 9 more

    Full schema: pland schema Salary

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/salaries/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("get-chat")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get_chat(ctx, id, data, dry_run, extra_params):
    """Get or create salary chat

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/" + id + "/chat",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("release-using-time-tracking", short_help="🔴 Release salary using time tracking")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_release_using_time_tracking(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Release salary using time tracking

    Body fields (--data JSON): timeStart (integer, required), timeEnd (integer, required), break (integer, required), timeTrackingId (string, required), drivingTime (integer, required), forceBreakTimeRemove (boolean), releaseReason (string)

    Full schema: pland describe salary release-using-time-tracking

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/releaseWithTimeTracking",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("release-using-job", short_help="🔴 Release salary using job")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_release_using_job(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Release salary using job

    Body fields (--data JSON): timeStart (integer, required), timeEnd (integer, required), break (integer, required), jobId (string, required), trackingJobDate (integer, required), drivingTime (integer), releaseReason (string)

    Full schema: pland describe salary release-using-job

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/releaseWithJob",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("get-groups")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get_groups(ctx, data, dry_run, extra_params):
    """Get salary groups

    Body fields (--data JSON): settings (object, required)

    Full schema: pland describe salary get-groups

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/getSalaryGroups",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("get-overview-for-users")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get_overview_for_users(ctx, from_, to, data, dry_run, extra_params):
    """Get salary overview for users

    Body fields (--data JSON): limit (integer), offset (integer), filters (object)

    Full schema: pland describe salary get-overview-for-users

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/overview/users",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("get-overview-for-objects")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get_overview_for_objects(ctx, from_, to, data, dry_run, extra_params):
    """Get salary overview for objects

    Body fields (--data JSON): limit (integer), offset (integer), filters (object)

    Full schema: pland describe salary get-overview-for-objects

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/overview/objects",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("get-user-absence-salaries")
@click.argument("USERID")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get_user_absence_salaries(ctx, userid, from_, to, extra_params):
    """Get user absence salaries

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + userid + "/absenceSalaries",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@salary_group.command("get-user-salaries")
@click.argument("USERID")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--include-for-tracking-date", "--includeForTrackingDate", "includeForTrackingDate", default=None, type=bool, help="Include salaries based on tracking date instead of salary period")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_get_user_salaries(ctx, userid, from_, to, includeForTrackingDate, extra_params):
    """Get user salaries

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + userid + "/salaries",
        query={"from": from_, "to": to, "includeForTrackingDate": includeForTrackingDate}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@salary_group.command("export-rows-in-background")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_export_rows_in_background(ctx, from_, to, data, dry_run, extra_params):
    """Export salary rows in background

    Body fields (--data JSON): rowSettings (object, required), rowExportSettings (object, required), exportEmail (string, required)

    Full schema: pland describe salary export-rows-in-background

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/exportSalaryRowsInBackground",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("export-rows")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_export_rows(ctx, from_, to, data, output, dry_run, extra_params):
    """Export salary rows

    Body fields (--data JSON): rowSettings (object, required), rowExportSettings (object, required)

    Full schema: pland describe salary export-rows

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/exportSalaryRows",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("export-for-objects")
@click.option("--export-type", "--exportType", "exportType", required=True, help="Type of export format (e.g., csv, excel, pdf)")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for the salary period (UTC timestamp) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_export_for_objects(ctx, exportType, from_, to, data, output, dry_run, extra_params):
    """Export salary data for objects

    Body fields (--data JSON): objectFilters (object), salariesFilters (object)

    Full schema: pland describe salary export-for-objects

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/objectExport",
        query={"exportType": exportType, "from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("release-all-times-in-time-frame", short_help="🔴 Release all times in time frame")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_release_all_times_in_time_frame(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Release all times in time frame

    Body fields (--data JSON): from (integer, required), to (integer, required), limit (integer), offset (integer), filters (object), advancedFilters (object)

    Full schema: pland describe salary release-all-times-in-time-frame

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/releaseInTimeFrame",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("release-job-occurrences", short_help="🔴 Release job occurrences")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_release_job_occurrences(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Release job occurrences

    Body fields (--data JSON): jobDates (array, required)

    Full schema: pland describe salary release-job-occurrences

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/releaseJobOccurrences",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("assign-time-tracking-to", short_help="🔴 Link a time tracking entry to its salary entry")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_assign_time_tracking_to(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Link a time tracking entry to its salary entry

    Body fields (--data JSON): timeTrackingId (string)

    Full schema: pland describe salary assign-time-tracking-to

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/assignTimeTracking",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@salary_group.command("export-salaries-for-users")
@click.option("--export-type", "--exportType", "exportType", default=None, help="Export format (e.g. csv, excel, pdf)")
@click.option("--from", "from_", default=None, type=Timestamp(), help="Start of the period (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", default=None, type=Timestamp(upper=True), help="End of the period (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_export_salaries_for_users(ctx, exportType, from_, to, data, dry_run, extra_params):
    """Export the salary list of all employees

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/export",
        query={"exportType": exportType, "from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@salary_group.command("lock-many-salaries", short_help="🔴 Lock several salary entries")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_salary_lock_many_salaries(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Lock several salary entries

    Body fields (--data JSON): ids (array)

    Full schema: pland describe salary lock-many-salaries

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/salaries/lockMany",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

def register(root):
    root.add_command(salary_group)
