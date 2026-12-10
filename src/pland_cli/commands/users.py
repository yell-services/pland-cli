"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("users", cls=ResourceGroup, short_help="Employees (Mitarbeiter): master data, contract and payroll data versions (Vertrags- und Lohndaten), vacation account (Urlaubskonto), tags.")
def users_group():
    """Employees (Mitarbeiter): master data, contract and payroll data versions (Vertrags- und Lohndaten), vacation account (Urlaubskonto), tags."""
    pass

@users_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of users to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of users to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--exclude-ids", "--excludeIds", "excludeIds", default=None, help="")
@click.option("--works-on-object", "--worksOnObject", "worksOnObject", default=None, help="")
@click.option("--based-on-object-manager", "--basedOnObjectManager", "basedOnObjectManager", default=None, help="")
@click.option("--name", "name", default=None, help="")
@click.option("--username", "username", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--employment", "employment", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--tags", "tags", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--worked-on-objects", "--workedOnObjects", "workedOnObjects", default=None, help="")
@click.option("--currently-working", "--currentlyWorking", "currentlyWorking", default=None, type=bool, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_list(ctx, limit, offset, sort, excludeIds, worksOnObject, basedOnObjectManager, name, username, status, employment, ids, tags, activityTypeId, workedOnObjects, currentlyWorking, fetch_all, extra_params):
    """List users

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/",
        query={"limit": limit, "offset": offset, "sort": sort, "excludeIds": excludeIds, "worksOnObject": worksOnObject, "basedOnObjectManager": basedOnObjectManager, "name": name, "username": username, "status": status, "employment": employment, "ids": ids, "tags": tags, "activityTypeId": activityTypeId, "workedOnObjects": workedOnObjects, "currentlyWorking": currentlyWorking}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_create(ctx, data, dry_run, extra_params):
    """Create a new user

    Body fields (--data JSON): chatId (string), id (number), general (UserGeneralStruct), access (UserAccess), contract (ContractStruct), contact (ContactStruct), address (AddressStruct), accessGroupId (string), jobs (array), setUpDone (boolean), location (LocationStruct), activityTypeIds (array), implementation (ImplementationStruct), workedOnObjectIds (array), tags (array), analytics (UserAnalyticsStruct)

    Full schema: pland schema User

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("get-last-number")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_last_number(ctx, fetch_all, extra_params):
    """Get last user number

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/lastNumber",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("get-distinct-values")
@click.option("--field-key", "--fieldKey", "fieldKey", required=True, help="Field name to get distinct values for (e.g., employment, tags, contact.city)")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_distinct_values(ctx, fieldKey, fetch_all, extra_params):
    """Get user distinct values

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/distinctValues",
        query={"fieldKey": fieldKey}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("count")
@click.option("--name", "name", default=None, help="")
@click.option("--username", "username", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--employment", "employment", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--exclude-ids", "--excludeIds", "excludeIds", default=None, help="")
@click.option("--tags", "tags", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--worked-on-objects", "--workedOnObjects", "workedOnObjects", default=None, help="")
@click.option("--works-on-object", "--worksOnObject", "worksOnObject", default=None, help="")
@click.option("--currently-working", "--currentlyWorking", "currentlyWorking", default=None, type=bool, help="")
@click.option("--based-on-object-manager", "--basedOnObjectManager", "basedOnObjectManager", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_count(ctx, name, username, status, employment, ids, excludeIds, tags, activityTypeId, workedOnObjects, worksOnObject, currentlyWorking, basedOnObjectManager, fetch_all, extra_params):
    """Count users

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/count",
        query={"name": name, "username": username, "status": status, "employment": employment, "ids": ids, "excludeIds": excludeIds, "tags": tags, "activityTypeId": activityTypeId, "workedOnObjects": workedOnObjects, "worksOnObject": worksOnObject, "currentlyWorking": currentlyWorking, "basedOnObjectManager": basedOnObjectManager}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("get-by-id")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_by_id(ctx, id, extra_params):
    """Get user by ID

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("delete", short_help="🔴 Delete user")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete user

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/users/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("update", short_help="🟡 Update user")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update user

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/users/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("update-many", short_help="🟡 Update multiple users")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_update_many(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update multiple users

    Body fields (--data JSON): ids (array, required), data (object, required), operator (string)

    Full schema: pland describe users update-many

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/users/many",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("get-chat")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_chat(ctx, id, data, dry_run, extra_params):
    """Get or create user chat

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/chat",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("generate-password", short_help="🔴 Generate new password for user")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_generate_password(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Generate new password for user

    Body fields (--data JSON): channel (string)

    Full schema: pland describe users generate-password

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/generatePassword",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("set-device-token")
@click.argument("TOKEN")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_set_device_token(ctx, token, data, dry_run, extra_params):
    """Set device token for push notifications

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/setDeviceToken/" + token + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("set-web-push-token")
@click.argument("TOKEN")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_set_web_push_token(ctx, token, data, dry_run, extra_params):
    """Set web push token for browser notifications

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/webPushToken/" + token + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("send-smsto-all", short_help="🔴 Send SMS credentials to all users")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_send_smsto_all(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send SMS credentials to all users

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/sendSMSToAllUsers",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("set-home-location")
@click.argument("USERID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_set_home_location(ctx, userid, data, dry_run, extra_params):
    """Set user home location

    Body fields (--data JSON): latitude (number, required), longitude (number, required)

    Full schema: pland describe users set-home-location

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + userid + "/location",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("set-profile-image")
@click.argument("USERID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_set_profile_image(ctx, userid, data, dry_run, extra_params):
    """Set user profile image

    Body fields (--data JSON): profileImage (string, required)

    Full schema: pland describe users set-profile-image

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + userid + "/profileImage",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("get-all-employment-types")
@click.option("--filter-passive-user-groups", "--filterPassiveUserGroups", "filterPassiveUserGroups", default=None, type=bool, help="Filter out passive user groups")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_all_employment_types(ctx, filterPassiveUserGroups, fetch_all, extra_params):
    """Get all employment types

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/allEmploymentTypes",
        query={"filterPassiveUserGroups": filterPassiveUserGroups}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("set-last-time-active")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_set_last_time_active(ctx, data, dry_run, extra_params):
    """Update user last active time

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/lastTimeActive",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("filter")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_filter(ctx, data, dry_run, extra_params):
    """Filter users with advanced criteria

    Body fields (--data JSON): filters (array, required), limit (integer), skip (integer)

    Full schema: pland describe users filter

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/filter",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("get-by-number")
@click.argument("USERNUMBER")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_by_number(ctx, usernumber, extra_params):
    """Get user by number

    Source: documented by pland"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + usernumber + "/byNumber",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("get-available-tags")
@click.option("--name", "name", default=None, help="")
@click.option("--username", "username", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--employment", "employment", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--exclude-ids", "--excludeIds", "excludeIds", default=None, help="")
@click.option("--tags", "tags", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--worked-on-objects", "--workedOnObjects", "workedOnObjects", default=None, help="")
@click.option("--works-on-object", "--worksOnObject", "worksOnObject", default=None, help="")
@click.option("--currently-working", "--currentlyWorking", "currentlyWorking", default=None, type=bool, help="")
@click.option("--based-on-object-manager", "--basedOnObjectManager", "basedOnObjectManager", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_available_tags(ctx, name, username, status, employment, ids, excludeIds, tags, activityTypeId, workedOnObjects, worksOnObject, currentlyWorking, basedOnObjectManager, fetch_all, extra_params):
    """Get available user tags

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/tags",
        query={"name": name, "username": username, "status": status, "employment": employment, "ids": ids, "excludeIds": excludeIds, "tags": tags, "activityTypeId": activityTypeId, "workedOnObjects": workedOnObjects, "worksOnObject": worksOnObject, "currentlyWorking": currentlyWorking, "basedOnObjectManager": basedOnObjectManager}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("update-own-language", short_help="🟡 Change your own language")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_update_own_language(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Change your own language

    Body fields (--data JSON): language (string)

    Full schema: pland describe users update-own-language

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/self/language",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("get-self-salaries")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start of the period (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on general (custom) fields, see GeneralFieldFilter")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End of the period (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_self_salaries(ctx, from_, generalFields, to, fetch_all, extra_params):
    """List your own salary entries

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/self/salaries",
        query={"from": from_, "generalFields": generalFields, "to": to}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("update-tag-relation", short_help="🟡 Add or remove tags on several employees")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_update_tag_relation(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Add or remove tags on several employees

    Body fields (--data JSON): operator (string), tags (array), userIds (array)

    Full schema: pland describe users update-tag-relation

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/updateTags",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("get-past-contract-versions")
@click.argument("ID")
@click.option("--at", "at", default=None, type=Timestamp(), help="Point in time whose valid version is returned (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--include", "include", default=None, help="Which version groups to include (e.g. past, planned)")
@click.option("--past-before", "--pastBefore", "pastBefore", default=None, type=Timestamp(), help="Return past versions valid before this time (epoch milliseconds), for paging Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--past-limit", "--pastLimit", "pastLimit", default=None, type=int, help="Maximum number of past versions to return")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_past_contract_versions(ctx, id, at, include, pastBefore, pastLimit, extra_params):
    """List contract versions of an employee

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "/contractVersions",
        query={"at": at, "include": include, "pastBefore": pastBefore, "pastLimit": pastLimit}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("publish-contract-version", short_help="🔴 Publish a new contract version")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_publish_contract_version(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Publish a new contract version

    Body fields (--data JSON): comment (string)

    Full schema: pland describe users publish-contract-version

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/contractVersions",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("preview-contract-version-leave")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_preview_contract_version_leave(ctx, id, data, dry_run, extra_params):
    """Preview the vacation effect of a contract change

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/contractVersions/leavePreview",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@users_group.command("move-planned-contract-version", short_help="🔴 Move a planned contract version to another date")
@click.argument("ID")
@click.argument("VERSIONID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_move_planned_contract_version(ctx, id, versionid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Move a planned contract version to another date

    Body fields (--data JSON): validFrom (integer)

    Full schema: pland describe users move-planned-contract-version

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/users/" + id + "/contractVersions/" + versionid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("delete-planned-contract-version", short_help="🔴 Delete a planned contract version")
@click.argument("ID")
@click.argument("VERSIONID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_delete_planned_contract_version(ctx, id, versionid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete a planned contract version

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/users/" + id + "/contractVersions/" + versionid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("get-leave-account")
@click.argument("ID")
@click.option("--as-of", "--asOf", "asOf", default=None, type=Timestamp(), help="Date the balance is computed for (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_leave_account(ctx, id, asOf, extra_params):
    """Get the vacation account of an employee

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "/leaveAccount",
        query={"asOf": asOf}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("get-leave-events")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_leave_events(ctx, id, extra_params):
    """List the vacation account entries of an employee

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "/leaveEvents",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("create-leave-correction", short_help="🔴 Book a correction on a vacation account")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_create_leave_correction(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Book a correction on a vacation account

    Body fields (--data JSON): amount (number), comment (string), kind (string), periodKey (string), type (string)

    Full schema: pland describe users create-leave-correction

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/leaveEvents",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("reverse-leave-event", short_help="🔴 Reverse a vacation account entry")
@click.argument("ID")
@click.argument("LEAVEEVENTID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_reverse_leave_event(ctx, id, leaveeventid, data, dry_run, assume_yes, confirm_token, extra_params):
    """Reverse a vacation account entry

    Body fields (--data JSON): comment (string)

    Full schema: pland describe users reverse-leave-event

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/leaveEvents/" + leaveeventid + "/reverse",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("list-leave-notices-for")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_list_leave_notices_for(ctx, id, extra_params):
    """List the leave notices of an employee

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "/leaveNotices",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("get-leave-periods")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_leave_periods(ctx, id, extra_params):
    """List the leave periods of an employee

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/" + id + "/leavePeriods",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@users_group.command("unassign-jobs-after-contract-end", short_help="🟡 Unassign an employee from jobs after their contract ends")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_unassign_jobs_after_contract_end(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Unassign an employee from jobs after their contract ends

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/users/" + id + "/unassignJobsAfterContractEnd",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@users_group.command("get-own")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_users_get_own(ctx, fetch_all, extra_params):
    """Get the user the API key belongs to

    Source: inferred from the pland dashboard, verified 2026-08-09"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/users/self",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(users_group)
