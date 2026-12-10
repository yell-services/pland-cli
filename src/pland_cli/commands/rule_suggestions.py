"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("rule-suggestions", cls=ResourceGroup, short_help="Rules Paula suggested from earlier decisions: accept or dismiss.")
def rule_suggestions_group():
    """Rules Paula suggested from earlier decisions: accept or dismiss."""
    pass

@rule_suggestions_group.command("list-pending")
@click.option("--chat-id", "--chatId", "chatId", default=None, help="Only suggestions from this chat")
@click.option("--socket-id", "--socketId", "socketId", default=None, help="Socket ID of the dashboard session, for live updates")
@click.option("--task-automation-id", "--taskAutomationId", "taskAutomationId", default=None, help="Only suggestions for this automation")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_rule_suggestions_list_pending(ctx, chatId, socketId, taskAutomationId, fetch_all, extra_params):
    """List the rules Paula suggested that wait for an answer

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/rule-suggestions/pending",
        query={"chatId": chatId, "socketId": socketId, "taskAutomationId": taskAutomationId}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@rule_suggestions_group.command("accept", short_help="🟡 Accept a rule Paula suggested")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_rule_suggestions_accept(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Accept a rule Paula suggested

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/rule-suggestions/" + id + "/accept",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@rule_suggestions_group.command("dismiss", short_help="🟡 Dismiss a rule Paula suggested")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_rule_suggestions_dismiss(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Dismiss a rule Paula suggested

    Body fields (--data JSON): dismissalReason (string)

    Full schema: pland describe rule-suggestions dismiss

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/rule-suggestions/" + id + "/dismiss",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

def register(root):
    root.add_command(rule_suggestions_group)
