"""Group descriptions and the hidden names a group also answers to."""
import json
import re

import click
import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli._codegen.extract import extract_operations
from pland_cli._codegen.generate import generate_modules
from pland_cli._codegen.groups import GROUP_ALIASES, GROUP_HELP
from pland_cli._codegen.naming import kebab
from pland_cli._codegen.spec import load_spec
from pland_cli.cli import main
from pland_cli.utils import output

PROD = "https://cloud-api.pland.app/v2"
_OPS = extract_operations(load_spec())
_GROUPS = {op.group for op in _OPS}

# First path segments that deliberately get no alias.
AMBIGUOUS = {
    "account": "only the password change lives there; an agent typing it may mean "
               "the key's own user (users), the company or pland billing",
    "auth": "the CLI's own auth group (API key setup) owns the name",
    "integrations": "split between banking and webhooks",
    "notification": "one letter off the notifications group, which an agent means and "
                    "Click already suggests; the path itself belongs to push-notifications",
}


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr(output, "USE_JSON", False)


def test_every_group_has_real_help():
    assert set(GROUP_HELP) == _GROUPS
    for group, text in GROUP_HELP.items():
        assert text and "\n" not in text and not text.endswith("-Operationen."), group
        assert main.commands[group].help == text, f"regenerate: {group}"
        assert main.commands[group].short_help == text, f"regenerate: {group}"


def test_root_help_shows_whole_group_lines():
    result = CliRunner().invoke(main, ["--help"], terminal_width=200)
    assert result.exit_code == 0, result.output
    commands = result.output.split("Commands:")[1]
    assert "..." not in commands  # Click's mark for a cut line
    assert GROUP_HELP["export-configs"] in commands


@pytest.mark.parametrize("alias, group", [
    ("objects", "customer-objects"),
    ("salaries", "salary"),
    ("timetracking", "time-tracking"),
    ("invoices", "invoice"),
    ("tours", "wrappers"),
    # the raw camelCase path segment works as well as its kebab form
    ("serviceReports", "service-report"),
    ("customFields", "custom-fields"),
])
def test_alias_resolves(alias, group):
    assert main.get_command(click.Context(main), alias) is main.commands[group]


def test_aliases_point_to_groups_and_shadow_nothing():
    for alias, group in GROUP_ALIASES.items():
        assert group in _GROUPS, alias
        assert alias not in main.commands, alias
        assert alias == kebab(alias), alias  # get_command looks names up in kebab form


def test_aliases_hidden_from_help():
    result = CliRunner().invoke(main, ["--help"])
    assert result.exit_code == 0, result.output
    listed = set(re.findall(r"^  (\S+)", result.output.split("Commands:")[1], re.MULTILINE))
    assert "customer-objects" in listed
    assert listed.isdisjoint(GROUP_ALIASES)


def test_get_and_get_by_id_alias():
    users, salary, payments = (main.commands[g] for g in ("users", "salary", "payments"))
    assert users.get_command(click.Context(users), "get") is users.commands["get-by-id"]
    assert salary.get_command(click.Context(salary), "get-by-id") is salary.commands["get"]
    # both exist: each keeps its own operation
    for name in ("get", "get-by-id"):
        assert payments.get_command(click.Context(payments), name) is payments.commands[name]
    assert "get" not in users.list_commands(click.Context(users))


@respx.mock
def test_alias_and_get_fallback_reach_the_api():
    route = respx.get(f"{PROD}/objects/o1").mock(return_value=httpx.Response(200, json={"_id": "o1"}))
    # alias, get fallback and a late global option in one call
    result = CliRunner().invoke(main, ["objects", "get-by-id", "o1", "--json"])
    assert result.exit_code == 0, result.output
    assert route.called
    assert json.loads(result.stdout) == {"_id": "o1"}


def test_unknown_group_stays_a_json_usage_error():
    result = CliRunner().invoke(main, ["salry", "list"])
    assert result.exit_code == 2
    error = json.loads(result.stderr)["error"]
    assert "No such command 'salry'. Did you mean 'salary'?" in error["title"]


def test_generation_refuses_a_group_without_help(tmp_path):
    (tmp_path / "users.py").write_text("# generated earlier\n")
    spec = {"paths": {"/new/": {"get": {"tags": ["Brand New"], "operationId": "listNew"}}}}
    with pytest.raises(ValueError, match="brand-new"):
        generate_modules(spec, tmp_path)
    assert (tmp_path / "users.py").exists()  # refused before the old modules were removed


def test_unaliased_first_segments_listed():
    segments = {op.path.strip("/").split("/")[0] for op in _OPS}
    missing = sorted(
        s for s in segments
        if not s.startswith("{")  # a path that starts with a parameter has no name to guess
        and kebab(s) not in _GROUPS and kebab(s) not in GROUP_ALIASES and s not in AMBIGUOUS
    )
    assert not missing, f"alias these in GROUP_ALIASES or list them in AMBIGUOUS: {missing}"
    assert not set(AMBIGUOUS) & set(GROUP_ALIASES)
