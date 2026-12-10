"""Click groups that also answer to the names agents guess, without listing them."""
from __future__ import annotations

import click

from pland_cli._codegen.groups import GROUP_ALIASES
from pland_cli._codegen.naming import kebab


class RootGroup(click.Group):
    """Finds a group by its API path name (objects, serviceReports) or a domain word (tours).

    Only get_command resolves aliases: list_commands, and with it --help and
    Click's 'Did you mean' list, shows real groups only.
    """

    def get_command(self, ctx: click.Context, cmd_name: str) -> click.Command | None:
        cmd = super().get_command(ctx, cmd_name)
        if cmd is None:
            name = kebab(cmd_name)
            cmd = super().get_command(ctx, GROUP_ALIASES.get(name, name))
        return cmd


_TWIN = {"get": "get-by-id", "get-by-id": "get"}


class ResourceGroup(click.Group):
    """A generated group: get and get-by-id stand in for each other where only one exists."""

    def get_command(self, ctx: click.Context, cmd_name: str) -> click.Command | None:
        cmd = super().get_command(ctx, cmd_name)
        if cmd is None and cmd_name in _TWIN:
            cmd = super().get_command(ctx, _TWIN[cmd_name])
        return cmd
