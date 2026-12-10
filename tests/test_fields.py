import json

import click
import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli.cli import main, repl_cmd
from pland_cli.utils import output

PROD = "https://cloud-api.pland.app/v2"


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr(output, "USE_JSON", False)
    monkeypatch.setattr(output, "FIELDS", None)


def test_project_dict_nested():
    data = {"_id": 1, "general": {"name": "a", "x": 2}, "y": 3}
    assert output.project(data, ["_id", "general.name"]) == {"_id": 1, "general": {"name": "a"}}


def test_project_list_maps_items():
    assert output.project([{"a": 1, "b": 2}, {"a": 3}, {"b": 4}], ["a"]) == [{"a": 1}, {"a": 3}, {}]


def test_project_through_nested_list():
    data = {"positions": [{"title": "t", "p": 1}]}
    assert output.project(data, ["positions.title"]) == {"positions": [{"title": "t"}]}


def test_project_unknown_paths_skipped():
    data = {"a": 1, "b": {"c": 2}}
    assert output.project(data, ["a", "zz", "a.deeper", "b.nope"]) == {"a": 1}
    assert output.project(data, ["a.deeper"]) == {}
    # the whole value wins over a sub-path of it
    assert output.project(data, ["b", "b.c"]) == {"b": {"c": 2}}


def test_no_match_hints_top_level_keys(capsys):
    output.set_json(True)
    output.set_fields("nme")
    output.out({"_id": 1, "general": {"name": "a"}})
    captured = capsys.readouterr()
    assert json.loads(captured.out) == {}
    assert "Top-level keys: _id, general" in captured.err


def test_no_match_through_nested_list_hints(capsys):
    output.set_json(True)
    output.set_fields("data.zz")
    output.out({"data": [{"a": 1}, {"a": 2}]})
    captured = capsys.readouterr()
    assert json.loads(captured.out) == {}
    assert "Top-level keys: data" in captured.err

    # a partial match is a match: items keep their place, no hint
    output.set_fields("data.a")
    output.out({"data": [{"a": 1}, {"b": 2}]})
    captured = capsys.readouterr()
    assert json.loads(captured.out) == {"data": [{"a": 1}, {}]}
    assert captured.err == ""


def test_fields_ignore_dry_run_out_ok_and_errors(capsys, tmp_path):
    output.set_json(True)
    output.set_fields("nothing")
    output.out_ok("done", {"id": "x"})
    assert json.loads(capsys.readouterr().out)["data"] == {"id": "x"}
    with pytest.raises(SystemExit):
        output.out_err(404, "Not Found", "missing")
    assert json.loads(capsys.readouterr().err)["error"]["status"] == 404

    result = CliRunner().invoke(
        main, ["users", "create", "--data", '{"a": 1}', "--dry-run", "--fields", "nothing"],
    )
    assert result.exit_code == 0, result.output
    preview = json.loads(result.stdout)
    assert preview["dry_run"] is True and preview["body"] == {"a": 1}

    ops = tmp_path / "ops.json"
    ops.write_text(json.dumps([{"group": "holiday", "command": "delete", "args": ["h1"]}]))
    batch = CliRunner().invoke(
        main, ["batch", "run", "--file", str(ops), "--dry-run", "--fields", "nothing"],
    )
    assert batch.exit_code == 0, batch.output
    assert json.loads(batch.stdout)["count"] == 1


@respx.mock
def test_fields_after_subcommand():
    respx.get(f"{PROD}/users/").mock(
        return_value=httpx.Response(200, json=[{"id": "u1", "general": {"name": "n", "x": 1}}])
    )
    late = CliRunner().invoke(main, ["users", "list", "--fields", "id,general.name"])
    assert late.exit_code == 0, late.output
    assert json.loads(late.stdout) == [{"id": "u1", "general": {"name": "n"}}]

    early = CliRunner().invoke(main, ["--fields", "id", "users", "list"])
    assert json.loads(early.stdout) == [{"id": "u1"}]

    # the REPL reuses the process: a late --fields must not leak into the next line
    plain = CliRunner().invoke(main, ["users", "list"])
    assert json.loads(plain.stdout) == [{"id": "u1", "general": {"name": "n", "x": 1}}]


def test_every_leaf_takes_the_global_options():
    pending: list[click.Command] = [main]
    missing = []
    while pending:
        cmd = pending.pop()
        if isinstance(cmd, click.Group):
            pending.extend(cmd.commands.values())
            continue
        if cmd is repl_cmd:  # takes them before `repl` only, see test_repl
            continue
        flags = {flag for p in cmd.params for flag in p.opts}
        missing += [f"{cmd.name} {f}" for f in ("--json", "--profile", "--fields") if f not in flags]
    assert missing == []
