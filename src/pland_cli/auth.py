from __future__ import annotations

import click

from pland_cli.core import config as config_mod
from pland_cli.core.client import PlandError, bootstrap_api_key
from pland_cli.core.config import DEFAULT_PROFILE, resolve_config, save_api_key
from pland_cli.utils import output as out_mod


@click.group("auth")
def auth_group() -> None:
    """API-Key verwalten."""


@auth_group.command("set-key")
@click.option("--profile", default=None, help="Target profile (default: the global --profile, else prod).")
@click.password_option("--key", prompt="API-Key", confirmation_prompt=False)
@click.pass_context
def set_key(ctx: click.Context, profile: str | None, key: str) -> None:
    """Speichert den API-Key in ~/.config/pland/config.toml (chmod 600)."""
    # pland --profile beta auth set-key must not overwrite the prod key
    profile = profile or ctx.obj.get("profile") or DEFAULT_PROFILE
    path = save_api_key(key, profile=profile, path=config_mod.CONFIG_PATH)
    click.echo(f"Key for profile '{profile}' saved → {path}")


@auth_group.command("bootstrap")
@click.option("--profile", default=None, help="Ziel-Profil (Default: aktuelles bzw. prod).")
@click.option(
    "--login-id", "login_id", prompt="pland Login-ID (Nummer)",
    help="Login ID / number (NOT stored).",
)
@click.password_option(
    "--password", prompt="pland Passwort", confirmation_prompt=False,
    help="Login password (NOT stored).",
)
@click.option("--name", default="pland-cli", help="Name for the new API key.")
@click.pass_context
def bootstrap(ctx: click.Context, profile: str | None, login_id: str, password: str, name: str) -> None:
    """Create a new API key via login and store only that key.

    The login ID (a number) and the password are used for the one-off login
    ONLY and are stored NOWHERE — just the resulting API key ends up
    in der Config. Tipp: Lass den Menschen die Eingabe machen (interaktiver
    prompt) rather than passing credentials as flags through the shell history.
    """
    out_mod.set_json(ctx.obj.get("as_json", False))
    profile = profile or ctx.obj.get("profile") or DEFAULT_PROFILE
    try:
        cfg = resolve_config(profile=profile)
    except ValueError as e:
        out_mod.out_fail(str(e), 2)
    try:
        key = bootstrap_api_key(cfg.base_url, login_id, password, name=name)
    except PlandError as e:
        out_mod.out_fail(f"Bootstrap fehlgeschlagen: {e}", 1)
    path = save_api_key(key, profile=profile, path=config_mod.CONFIG_PATH)
    # NEVER print the key itself — only confirm.
    out_mod.out({"profile": profile, "saved_to": str(path), "key_created": True})


@auth_group.command("status")
@click.pass_context
def status(ctx: click.Context) -> None:
    """Show profile, base URL and whether a key is present, without printing it."""
    out_mod.set_json(ctx.obj.get("as_json", False))
    try:
        cfg = resolve_config(profile=ctx.obj.get("profile"))
    except ValueError as e:
        out_mod.out_fail(str(e), 2)
    out_mod.out({
        "profile": cfg.profile,
        "base_url": cfg.base_url,
        "has_key": bool(cfg.api_key),
    })


def register_auth(root: click.Group) -> None:
    root.add_command(auth_group)
