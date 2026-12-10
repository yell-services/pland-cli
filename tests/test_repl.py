import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli.cli import main


@pytest.fixture
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    # click_repl decides at import; under `pytest -s` a TTY stdin would open a prompt
    monkeypatch.setattr("click_repl._repl.ISATTY", False)


def test_repl_command_exists():
    result = CliRunner().invoke(main, ["repl", "--help"])
    assert result.exit_code == 0


def test_bare_invocation_starts_repl(monkeypatch):
    called = {}
    import pland_cli.cli as cli_mod
    monkeypatch.setattr(cli_mod, "_start_repl", lambda ctx: called.setdefault("yes", True))
    CliRunner().invoke(main, [])
    assert called.get("yes") is True


@respx.mock
def test_repl_runs_a_line_with_the_startup_profile(_env):
    route = respx.get("https://beta-api.pland.app/v2/users/").mock(
        return_value=httpx.Response(200, json=[{"id": "u1"}])
    )
    result = CliRunner().invoke(main, ["--profile", "beta", "repl"], input="users list\n")
    assert result.exit_code == 0, result.output
    assert route.called
    assert '"u1"' in result.stdout


@pytest.mark.parametrize("late", [["--profile", "beta"], ["--json"], ["--fields", "_id"]])
@respx.mock
def test_repl_rejects_a_late_global_option(_env, late):
    # click_repl re-runs main with the startup params per line, so a late
    # global option on the repl leaf would be dropped silently
    result = CliRunner().invoke(main, ["repl", *late], input="users list\n")
    assert result.exit_code == 2
    assert late[0] in result.stderr
