"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("absences", cls=ResourceGroup, short_help="Absences (Abwesenheiten): vacation and sick leave, approval, replacements, vacation entitlements, statistics.")
def absences_group():
    """Absences (Abwesenheiten): vacation and sick leave, approval, replacements, vacation entitlements, statistics."""
    pass

@absences_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--user-ids-by-name", "--userIdsByName", "userIdsByName", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--user", "user", default=None, help="")
@click.option("--user-ids", "--userIds", "userIds", default=None, help="")
@click.option("--object-managers", "--objectManagers", "objectManagers", default=None, help="")
@click.option("--not-finished", "--notFinished", "notFinished", default=None, help="")
@click.option("--assigned", "assigned", default=None, help="")
@click.option("--object", "object", default=None, help="")
@click.option("--end", "end", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--dt-end-from", "--dtEndFrom", "dtEndFrom", default=None, type=Timestamp(), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--dt-end-to", "--dtEndTo", "dtEndTo", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--dt-start-to", "--dtStartTo", "dtStartTo", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--absence-pay-type", "--absencePayType", "absencePayType", default=None, help="")
@click.option("--absence-type", "--absenceType", "absenceType", default=None, help="Allowed: open, approved, declined, assigned.")
@click.option("--affected-object-ids", "--affectedObjectIds", "affectedObjectIds", default=None, help="")
@click.option("--employment-user-ids", "--employmentUserIds", "employmentUserIds", default=None, help="")
@click.option("--user-ids-by-tag", "--userIdsByTag", "userIdsByTag", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_list(ctx, limit, offset, sort, userIdsByName, status, ids, user, userIds, objectManagers, notFinished, assigned, object, end, dtEndFrom, dtEndTo, dtStartTo, absencePayType, absenceType, affectedObjectIds, employmentUserIds, userIdsByTag, generalField, fetch_all, extra_params):
    """List Absence

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/",
        query={"limit": limit, "offset": offset, "sort": sort, "userIdsByName": userIdsByName, "status": status, "ids": ids, "user": user, "userIds": userIds, "objectManagers": objectManagers, "notFinished": notFinished, "assigned": assigned, "object": object, "end": end, "dtEndFrom": dtEndFrom, "dtEndTo": dtEndTo, "dtStartTo": dtStartTo, "absencePayType": absencePayType, "absenceType": absenceType, "affectedObjectIds": affectedObjectIds, "employmentUserIds": employmentUserIds, "userIdsByTag": userIdsByTag, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_create(ctx, data, dry_run, extra_params):
    """Create new absence

    Body fields (--data JSON): chatId (string), userId (string), type (integer), payTypeAbsenceId (string), calculationType (string), desc (string), dtStart (string), dtEnd (string), daysAbsent (number), startHalf (boolean), endHalf (boolean), days (array), dayCountMismatch (object), fullDay (boolean), approvedBy (string), declinedBy (string), affectedJobs (array), isAssigned (boolean), attachments (array), imageIds (array), objectManagerIds (array), declineComment (string), sendEmailToCustomer (boolean), affectedObjectIds (array), absencePaidTimeArray (array), … and 2 more

    Full schema: pland schema Absence

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@absences_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get(ctx, id, extra_params):
    """Get Absence

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("delete", short_help="🟡 Delete absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete absence

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/absences/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("update", short_help="🟡 Update absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update absence

    Body fields (--data JSON): dtStart (integer|string), dtEnd (integer|string), daysAbsent (number), type (integer), desc (string), payTypeAbsenceId (string), calculationType (string), imageIds (array)

    Full schema: pland describe absences update

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/absences/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("list-personal")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of absences to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of absences to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--status", "status", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--absence-pay-type", "--absencePayType", "absencePayType", default=None, help="")
@click.option("--absence-type", "--absenceType", "absenceType", default=None, help="Allowed: open, approved, declined, assigned.")
@click.option("--dt-end-from", "--dtEndFrom", "dtEndFrom", default=None, type=Timestamp(), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--dt-end-to", "--dtEndTo", "dtEndTo", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--dt-start-to", "--dtStartTo", "dtStartTo", default=None, type=Timestamp(upper=True), help="Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_list_personal(ctx, limit, offset, sort, status, ids, absencePayType, absenceType, dtEndFrom, dtEndTo, dtStartTo, generalField, fetch_all, extra_params):
    """List personal absences

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/self",
        query={"limit": limit, "offset": offset, "sort": sort, "status": status, "ids": ids, "absencePayType": absencePayType, "absenceType": absenceType, "dtEndFrom": dtEndFrom, "dtEndTo": dtEndTo, "dtStartTo": dtStartTo, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("approve", short_help="🟡 Approve absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_approve(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Approve absence

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/" + id + "/approve",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("decline", short_help="🟡 Decline absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_decline(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Decline absence

    Body fields (--data JSON): declineComment (string)

    Full schema: pland describe absences decline

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/" + id + "/decline",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("cancel", short_help="🟡 Cancel absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_cancel(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Cancel absence

    Body fields (--data JSON): declineComment (string)

    Full schema: pland describe absences cancel

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/" + id + "/cancel",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("assign-replacements", short_help="🟡 Assign absence replacements")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_assign_replacements(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Assign absence replacements

    Body fields (--data JSON): replacements (array, required)

    Full schema: pland describe absences assign-replacements

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/" + id + "/assign",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("get-user-vacation-days")
@click.argument("USERID")
@click.option("--from", "from_", required=True, help="Start date for the calculation period (UTC timestamp)")
@click.option("--to", "to", required=True, help="End date for the calculation period (UTC timestamp)")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get_user_vacation_days(ctx, userid, from_, to, extra_params):
    """Get user vacation days

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + userid + "/vacationDays",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("get-user-days-absent")
@click.argument("USERID")
@click.option("--from", "from_", required=True, help="Start date for the absence period (UTC timestamp)")
@click.option("--to", "to", required=True, help="End date for the absence period (UTC timestamp)")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get_user_days_absent(ctx, userid, from_, to, extra_params):
    """Get user days absent

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + userid + "/daysAbsent",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("approve-many", short_help="🔴 Approve several absences at once")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_approve_many(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Approve several absences at once

    Body fields (--data JSON): ids (array)

    Full schema: pland describe absences approve-many

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/approve",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("get-capacities")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start of the period (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End of the period (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get_capacities(ctx, from_, to, fetch_all, extra_params):
    """Get staff capacity per day in a period

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/capacities",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("create-for-multiple-users", short_help="🔴 Create the same absence for several employees")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_create_for_multiple_users(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create the same absence for several employees

    Body fields (--data JSON): absence (object), approve (boolean), userIds (array)

    Full schema: pland describe absences create-for-multiple-users

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/createForMultipleUsers",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("preview-days", short_help="🟡 Preview how many days an absence would take for an employee")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_preview_days(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Preview how many days an absence would take for an employee

    Body fields (--data JSON): dayOverrides (any), dtEnd (integer), dtStart (integer), endHalf (boolean), payTypeAbsenceId (string), startHalf (boolean), userId (string)

    Full schema: pland describe absences preview-days

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/dayPreview",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("preview-days-for-multiple-users", short_help="🟡 Preview the absence day count for several employees")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_preview_days_for_multiple_users(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Preview the absence day count for several employees

    Body fields (--data JSON): dtEnd (integer), dtStart (integer), endHalf (boolean), payTypeAbsenceId (string), startHalf (boolean), userIds (array)

    Full schema: pland describe absences preview-days-for-multiple-users

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/dayPreview/multiple",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("delete-many", short_help="🔴 Delete several absences at once")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_delete_many(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete several absences at once

    Body fields (--data JSON): ids (array)

    Full schema: pland describe absences delete-many

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/delete",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("list-holiday-claims")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on general (custom) fields, see GeneralFieldFilter")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_list_holiday_claims(ctx, generalFields, fetch_all, extra_params):
    """List vacation entitlements of employees

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/holidayClaim/",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("create-holiday-claim", short_help="🔴 Add a vacation entitlement for an employee")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_create_holiday_claim(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Add a vacation entitlement for an employee

    Body fields (--data JSON): comment (string), days (number), userId (string), year (integer)

    Full schema: pland describe absences create-holiday-claim

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/holidayClaim/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("update-holiday-claim", short_help="🔴 Update a vacation entitlement")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_update_holiday_claim(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update a vacation entitlement

    Body fields (--data JSON): comment (string), days (number), userId (string), year (integer)

    Full schema: pland describe absences update-holiday-claim

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/absences/holidayClaim/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("delete-holiday-claim", short_help="🔴 Delete a vacation entitlement")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_delete_holiday_claim(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete a vacation entitlement

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/absences/holidayClaim/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("get-statistics")
@click.option("--socket-id", "--socketId", "socketId", default=None, help="Socket connection ID that receives live progress updates")
@click.option("--year", "year", default=None, type=int, help="Year, e.g. 2026")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get_statistics(ctx, socketId, year, fetch_all, extra_params):
    """Get absence statistics for a year

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/statistics",
        query={"socketId": socketId, "year": year}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("get-statistics-employees")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on general (custom) fields, see GeneralFieldFilter")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get_statistics_employees(ctx, generalFields, fetch_all, extra_params):
    """List employees with their absence statistics

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/statistics/employees",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("refresh-statistics", short_help="🟡 Recompute the absence statistics")
@click.option("--year", "year", default=None, type=int, help="Year, e.g. 2026")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_refresh_statistics(ctx, year, data, dry_run, assume_yes, confirm_token, extra_params):
    """Recompute the absence statistics

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/statistics/refresh",
        query={"year": year}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("get-type-usage")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_get_type_usage(ctx, fetch_all, extra_params):
    """Get how often each absence type is used

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/typeUsage",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("assign-single-replacement", short_help="🟡 Assign one replacement for a job affected by an absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_assign_single_replacement(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Assign one replacement for a job affected by an absence

    Body fields (--data JSON): replacement (any)

    Full schema: pland describe absences assign-single-replacement

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/absences/" + id + "/assignReplacement",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("assign-wrapper", short_help="🟡 Hand a tour of an absent employee to another employee")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_assign_wrapper(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Hand a tour of an absent employee to another employee

    Body fields (--data JSON): userId (string), wrapperId (string)

    Full schema: pland describe absences assign-wrapper

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/" + id + "/assignWrapper",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("can-notify-customers")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_can_notify_customers(ctx, id, extra_params):
    """Check whether customers can be notified about an absence

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/" + id + "/notifyCustomer",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("recalculate-paid-time", short_help="🔴 Recalculate the paid time of an absence")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_recalculate_paid_time(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Recalculate the paid time of an absence

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/absences/" + id + "/recalculatePaidTime",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@absences_group.command("count")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_count(ctx, fetch_all, extra_params):
    """Count absences

    Source: inferred from the pland dashboard, verified 2026-08-09"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/count",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@absences_group.command("count-new")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_absences_count_new(ctx, fetch_all, extra_params):
    """Count new absences

    Source: inferred from the pland dashboard, verified 2026-08-09"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/absences/countNewEntities",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(absences_group)
