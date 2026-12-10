import json

import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli.cli import main
from pland_cli.utils import output

PROD = "https://cloud-api.pland.app/v2"


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr(output, "USE_JSON", False)


def _on_tty(monkeypatch):
    monkeypatch.setattr("pland_cli.cli._stdout_is_tty", lambda: True)


@respx.mock
def test_json_after_subcommand(monkeypatch):
    # on a TTY, so JSON can only come from the late flag, not the piped default
    _on_tty(monkeypatch)
    respx.get(f"{PROD}/users/").mock(return_value=httpx.Response(200, json=[{"id": "u1"}]))
    result = CliRunner().invoke(main, ["users", "list", "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout) == [{"id": "u1"}]
    assert output.USE_JSON is True


@respx.mock
def test_profile_after_subcommand():
    route = respx.get("https://beta-api.pland.app/v2/users/").mock(
        return_value=httpx.Response(200, json=[])
    )
    result = CliRunner().invoke(main, ["users", "list", "--profile", "beta"])
    assert result.exit_code == 0, result.output
    assert route.calls.last.request.url.host == "beta-api.pland.app"


@respx.mock
def test_late_profile_does_not_leak_into_the_next_repl_line():
    # the REPL runs every line on the same obj, so a cached client could outlive its profile
    respx.get("https://beta-api.pland.app/v2/users/").mock(return_value=httpx.Response(200, json=[]))
    respx.get(f"{PROD}/users/").mock(return_value=httpx.Response(200, json=[]))
    shared: dict = {}
    for args in (["users", "list"], ["users", "list", "--profile", "beta"], ["users", "list"]):
        result = CliRunner().invoke(main, args, obj=shared)
        assert result.exit_code == 0, result.output
    assert [c.request.url.host for c in respx.calls] == [
        "cloud-api.pland.app", "beta-api.pland.app", "cloud-api.pland.app",
    ]


def test_json_default_without_tty():
    result = CliRunner().invoke(main, ["describe", "users", "list"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["command"] == "list"
    # rich's pretty JSON parses too; the switch is what tells them apart
    assert output.USE_JSON is True


@respx.mock
def test_error_human_on_tty_json_when_piped(monkeypatch):
    respx.get(f"{PROD}/users/").mock(return_value=httpx.Response(400, json={"message": "Bad"}))
    with monkeypatch.context() as m:
        _on_tty(m)
        human = CliRunner().invoke(main, ["users", "list"])
    assert human.exit_code == 1
    assert "✗ HTTP 400" in human.stderr
    piped = CliRunner().invoke(main, ["users", "list"])
    assert piped.exit_code == 1
    assert json.loads(piped.stderr)["ok"] is False


def _err_json(result) -> dict:
    payload = json.loads(result.stderr)
    assert payload["ok"] is False
    return payload["error"]


def test_missing_key_json_when_piped(monkeypatch):
    monkeypatch.delenv("PLAND_API_KEY")
    result = CliRunner().invoke(main, ["users", "list"])
    assert result.exit_code == 3
    assert "No API key" in _err_json(result)["title"]


def test_unknown_profile_json_when_piped():
    result = CliRunner().invoke(main, ["users", "list", "--profile", "bogus"])
    assert result.exit_code == 2
    assert "bogus" in _err_json(result)["title"]


def test_usage_error_json_with_suggestion_when_piped():
    result = CliRunner().invoke(main, ["users", "list", "--limt", "1"])
    assert result.exit_code == 2
    error = _err_json(result)
    assert "Did you mean '--limit'?" in error["title"]
    assert "'main users list --help'" in error["detail"]


def test_late_json_formats_an_error_raised_before_it_is_parsed(monkeypatch):
    # parsing stops at --bogus, so the --json callback never runs: the raw args decide
    _on_tty(monkeypatch)
    result = CliRunner().invoke(main, ["users", "list", "--bogus", "--json"])
    assert result.exit_code == 2
    assert "--bogus" in _err_json(result)["title"]


def test_guard_refusal_json_when_piped(monkeypatch, tmp_path):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    result = CliRunner().invoke(main, ["users", "update", "x", "--data", "{}"])
    assert result.exit_code == 2
    assert "--yes" in _err_json(result)["title"]


def test_errors_stay_plain_on_tty(monkeypatch):
    _on_tty(monkeypatch)
    monkeypatch.delenv("PLAND_API_KEY")
    no_key = CliRunner().invoke(main, ["users", "list"])
    assert no_key.exit_code == 3
    assert no_key.stderr == "No API key set. Set PLAND_API_KEY or run `pland auth set-key`.\n"
    usage = CliRunner().invoke(main, ["users", "list", "--limt", "1"])
    assert usage.exit_code == 2
    assert usage.stderr == (
        "Usage: main users list [OPTIONS]\n"
        "Try 'main users list --help' for help.\n\n"
        "Error: No such option '--limt'. Did you mean '--limit'?\n"
    )


@respx.mock
def test_flag_lookalike_value_untouched(monkeypatch):
    _on_tty(monkeypatch)
    route = respx.get(f"{PROD}/users/").mock(return_value=httpx.Response(200, json=[]))
    result = CliRunner().invoke(main, ["users", "list", "--extra-params", '{"q":"--json"}'])
    assert result.exit_code == 0, result.output
    assert route.calls.last.request.url.params["q"] == "--json"
    assert output.USE_JSON is False
