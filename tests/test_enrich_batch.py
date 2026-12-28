import json
import re
from pathlib import Path

import click
import httpx
import pytest
import respx
from click.testing import CliRunner

import pland_cli.commands as commands_pkg
from pland_cli.cli import main
from pland_cli.core.client import PlandError
from pland_cli.enrichment.batch import (
    ResolvedEntry,
    _operation_index,
    execute,
    format_plan,
    max_risk,
    resolve_entries,
)


def test_max_risk_of_empty_list_is_free():
    assert max_risk([]) == "free"


def test_max_risk_picks_highest():
    assert max_risk(["free", "free"]) == "free"
    assert max_risk(["free", "confirm"]) == "confirm"
    assert max_risk(["confirm", "critical", "free"]) == "critical"


def test_max_risk_rejects_unknown_level():
    with pytest.raises(ValueError, match="unknown risk level"):
        max_risk(["free", "nonsense"])


def test_resolve_fills_method_path_and_risk():
    resolved = resolve_entries([
        {"group": "salary", "command": "release-using-time-tracking",
         "data": {"timeTrackingId": "t1"}},
    ])
    assert len(resolved) == 1
    entry = resolved[0]
    assert entry.index == 0
    assert entry.method == "post"
    assert entry.path == "/salaries/releaseWithTimeTracking"
    assert entry.risk == "critical"
    assert entry.data == {"timeTrackingId": "t1"}


def test_resolve_substitutes_path_params_in_order():
    resolved = resolve_entries([
        {"group": "jobs", "command": "view", "args": ["abc123"]},
    ])
    assert resolved[0].path == "/jobs/abc123"
    assert resolved[0].method == "get"
    assert resolved[0].risk == "free"


def test_resolve_rejects_unknown_command():
    with pytest.raises(click.ClickException, match="entry 0: unknown command 'salary nope'"):
        resolve_entries([{"group": "salary", "command": "nope"}])


def test_resolve_rejects_wrong_arg_count():
    with pytest.raises(click.ClickException, match="entry 1: expects 1 path argument, got 0"):
        resolve_entries([
            {"group": "jobs", "command": "view", "args": ["ok"]},
            {"group": "jobs", "command": "view"},
        ])


def test_resolve_rejects_non_object_entry():
    with pytest.raises(click.ClickException, match="entry 0: must be a JSON object"):
        resolve_entries(["oops"])


def test_resolve_rejects_non_list_args():
    with pytest.raises(click.ClickException, match="entry 0: 'args' must be a JSON array"):
        resolve_entries([{"group": "jobs", "command": "view", "args": 42}])


def test_resolve_rejects_dict_args():
    with pytest.raises(click.ClickException, match="entry 0: 'args' must be a JSON array"):
        resolve_entries([{"group": "jobs", "command": "view", "args": {"jobId": "abc"}}])


@pytest.mark.parametrize("entry", [
    # Row 1: gate says confirm (DELETE /holidays/{id}), would send DELETE /users/USERID.
    {"group": "holiday", "command": "delete", "args": ["../../users/USERID"]},
    # Row 2: gate says confirm, would send the 🔴 mass-delete DELETE /notifications/delete.
    {"group": "jobs", "command": "delete", "args": ["../notifications/delete"]},
    # Row 3: gate says free, would send PATCH /api_key/KEYID.
    {"group": "articles", "command": "update", "args": ["../api_key/KEYID"]},
    # the client refuses this one too, but only when it is its turn, in the middle of the run
    {"group": "holiday", "command": "delete", "args": [".."]},
])
def test_resolve_rejects_path_arguments_that_escape_their_segment(entry):
    """A '/' in a path argument makes the gated path differ from the sent one."""
    with pytest.raises(click.ClickException, match="must not contain '/'"):
        resolve_entries([entry])


def test_resolve_refuses_a_write_with_required_query_parameters():
    """jobs delete needs splitDate and type, which no batch entry can carry."""
    with pytest.raises(click.ClickException, match="requires query parameters"):
        resolve_entries([{"group": "jobs", "command": "delete", "args": ["a1"]}])


def test_resolve_refuses_a_get_with_required_query_parameters():
    """The limitation is about the entry format, so it holds for reads too."""
    with pytest.raises(click.ClickException, match=r"requires query parameters \['fieldKey'\]"):
        resolve_entries([{"group": "assignments", "command": "get-distinct-field-values"}])


def test_resolve_rejects_non_object_data():
    with pytest.raises(click.ClickException, match="entry 0: 'data' must be a JSON object"):
        resolve_entries([{"group": "jobs", "command": "create", "data": 42}])


def test_resolve_rejects_data_on_a_get():
    """A GET sends no body; a preview showing one would not be the request that runs."""
    with pytest.raises(click.ClickException, match="entry 0: 'jobs view' is a GET"):
        resolve_entries([{"group": "jobs", "command": "view", "args": ["x"], "data": {"a": 1}}])


def test_resolve_treats_null_args_as_no_path_arguments():
    resolved = resolve_entries([{"group": "jobs", "command": "create", "args": None}])
    assert resolved[0].path == "/jobs/v2"


def test_resolve_rejects_empty_dict_args():
    """Falsy non-lists must not slip through as an implicit empty arg list."""
    with pytest.raises(click.ClickException, match="entry 0: 'args' must be a JSON array"):
        resolve_entries([{"group": "jobs", "command": "view", "args": {}}])


def test_runtime_risk_matches_generated_risk():
    """batch classifies at run time; the generator baked risk into the source.

    If these ever disagree, a single gate would understate what a batch does.
    """
    generated: dict[tuple[str, str], str] = {}
    for source in Path(commands_pkg.__path__[0]).glob("*.py"):
        text = source.read_text()
        for match in re.finditer(
            r'def _cmd_([a-z0-9_]+)\(.*?risk="([a-z]+)"', text, re.DOTALL
        ):
            generated["_cmd_" + match.group(1)] = match.group(2)

    checked = 0
    refused = 0
    for (group, command), op in _operation_index().items():
        func = "_cmd_" + f"{group}_{command}".replace("-", "_")
        if func not in generated:
            continue
        entry = {"group": group, "command": command, "args": ["x"] * len(op.path_params)}
        if any(p.get("required") for p in op.query_params):
            # resolve_entries refuses these outright, so they have no runtime
            # risk to compare. Assert the refusal rather than merely skipping.
            with pytest.raises(click.ClickException, match="requires query parameters"):
                resolve_entries([entry])
            refused += 1
            continue
        expected = resolve_entries([entry])[0].risk
        assert generated[func] == expected, f"{group} {command}"
        checked += 1
    # Exact, not a floor: 494 generated commands map onto a spec operation and
    # 43 of them carry a required query parameter. If either number moves, the
    # comparison surface changed and this test must be re-read, not re-tuned.
    # Moved twice by the overlay: the /stornos/ collection added `list` and
    # `count` to the comparison and `get-distinct-values` to the refused
    # (479/43 -> 481/44), then invoice `get-referenced-faktura-documents`, a
    # plain GET with no required query parameter (481/44 -> 482/44). Then the
    # overlay dropped PATCH /company, whose handler the API cannot resolve
    # (482/44 -> 481/44). 0.8.0 merged the fresh upstream spec, whose two new
    # GETs (documents `get-tags`, tasks `get-forms`) need no query parameter
    # (481/44 -> 483/44). Then the overlay dropped 35 operations the API no
    # longer serves, one of them the refused complaints `get-distinct-values`,
    # and the reminder templates gained `list` on their trailing-slash path
    # (483/44 -> 450/43).
    # 0.8.0: discovered routes add 518 operations, 8 of them with a query
    # parameter a server answer proved required (450/43 -> 960/51). The
    # required_params sweep found one more on two jobs reads (960/51 -> 958/53).
    assert (checked, refused) == (958, 53), f"compared {checked}, refused {refused}"


def _entry(i, group, command, method, path, risk):
    return ResolvedEntry(index=i, group=group, command=command, method=method,
                         path=path, risk=risk, data=None)


def test_plan_groups_and_counts():
    plan = format_plan([
        _entry(0, "salary", "release-using-time-tracking", "post", "/salaries/releaseWithTimeTracking", "critical"),
        _entry(1, "salary", "release-using-time-tracking", "post", "/salaries/releaseWithTimeTracking", "critical"),
        _entry(2, "jobs", "create", "post", "/jobs/v2", "free"),
    ])
    assert "Plan: 3 operations" in plan
    # Pin the exact rendered line: marker bound to its own operation
    assert "    2 x  salary release-using-time-tracking  🔴" in plan
    assert "    1 x  jobs create  🟢" in plan


def test_plan_lists_deletes_individually():
    plan = format_plan([
        _entry(0, "jobs", "delete", "delete", "/jobs/a1", "confirm"),
        _entry(1, "jobs", "delete", "delete", "/jobs/b2", "confirm"),
    ])
    # Pin the exact rendered lines: marker bound to each deletion
    assert "  [0] jobs delete  /jobs/a1  🟡" in plan
    assert "  [1] jobs delete  /jobs/b2  🟡" in plan
    # Ensure deletions are listed individually, not aggregated
    assert "2 x" not in plan


def test_plan_preserves_first_appearance_ordering():
    """Verify that groups appear in first-appearance order, not sorted."""
    plan = format_plan([
        _entry(0, "salary", "release-using-time-tracking", "post", "/salaries/releaseWithTimeTracking", "critical"),
        _entry(1, "jobs", "create", "post", "/jobs/v2", "free"),
        _entry(2, "salary", "release-using-time-tracking", "post", "/salaries/releaseWithTimeTracking", "critical"),
    ])
    # Pin the exact lines with their markers
    salary_line = "    2 x  salary release-using-time-tracking  🔴"
    jobs_line = "    1 x  jobs create  🟢"
    assert salary_line in plan
    assert jobs_line in plan
    # Verify salary appears before jobs (first-appearance order)
    assert plan.index(salary_line) < plan.index(jobs_line)


class _FakeClient:
    def __init__(self, fail_on: set[str] | None = None, timeout_on: set[str] | None = None):
        self.calls: list[tuple[str, str, dict | None]] = []
        self.fail_on = fail_on or set()
        self.timeout_on = timeout_on or set()

    def _maybe_fail(self, path):
        if path in self.timeout_on:
            raise httpx.ReadTimeout("timed out")
        if path in self.fail_on:
            raise PlandError(409, "Conflict", "already exists", {})

    def post(self, path, json=None, params=None, files=None, data=None):
        self.calls.append(("post", path, json))
        self._maybe_fail(path)
        return {"_id": "new"}

    def get(self, path, params=None):
        self.calls.append(("get", path, None))
        self._maybe_fail(path)
        return {}

    def delete(self, path, params=None, json=None):
        self.calls.append(("delete", path, json))
        self._maybe_fail(path)
        return {}


def test_execute_calls_every_entry_in_order(monkeypatch, tmp_path):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    entries = [
        _entry(0, "jobs", "create", "post", "/jobs/v2", "free"),
        _entry(1, "jobs", "view", "get", "/jobs/x1", "free"),
    ]
    entries[0].data = {"a": 1}
    ok, failures = execute(client, entries)
    assert ok == 2 and failures == []
    assert client.calls == [("post", "/jobs/v2", {"a": 1}), ("get", "/jobs/x1", None)]


def test_execute_stops_at_the_first_failure(monkeypatch, tmp_path):
    """A delete and the release that replaces it: without the delete, the release pays twice."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient(fail_on={"/salaries/old"})
    ok, failures = execute(client, [
        _entry(0, "jobs", "view", "get", "/jobs/ok1", "free"),
        _entry(1, "salary", "delete", "delete", "/salaries/old", "critical"),
        _entry(2, "salary", "release-using-time-tracking", "post",
               "/salaries/releaseWithTimeTracking", "critical"),
    ])
    assert ok == 1
    assert [(f["index"], f["status"], f["mayHaveGoneThrough"]) for f in failures] == [(1, 409, False)]
    assert [c[1] for c in client.calls] == ["/jobs/ok1", "/salaries/old"]


@pytest.mark.parametrize("path, risk", [("/jobs/bad", "free"), ("/absences/bad", "confirm")])
def test_execute_stops_whatever_the_tier(monkeypatch, tmp_path, path, risk):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient(fail_on={path})
    ok, _ = execute(client, [
        _entry(0, "x", "delete", "delete", path, risk),
        _entry(1, "jobs", "view", "get", "/jobs/ok", "free"),
    ])
    assert ok == 0
    assert [c[1] for c in client.calls] == [path]


def test_execute_audits_one_line_per_executed_entry(monkeypatch, tmp_path):
    log = tmp_path / "a.jsonl"
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: log)
    client = _FakeClient(fail_on={"/absences/bad"})
    execute(client, [
        _entry(0, "jobs", "view", "get", "/jobs/ok1", "free"),
        _entry(1, "absences", "delete", "delete", "/absences/bad", "confirm"),
    ])
    lines = log.read_text().splitlines()
    assert len(lines) == 2
    assert json.loads(lines[0])["decision"] == "batch_ok"
    # The audit trail is the only forensic record a batch leaves, so pin every
    # field execute() writes, not just the decision.
    record = json.loads(lines[1])
    assert record["decision"] == "batch_failed"
    assert record["batch_index"] == 1
    assert record["method"] == "DELETE"
    assert record["path"] == "/absences/bad"
    assert record["risk"] == "confirm"


def test_execute_marks_an_entry_without_an_answer(monkeypatch, tmp_path):
    """A timeout is not a refusal: pland may have carried the request out."""
    log = tmp_path / "a.jsonl"
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: log)
    client = _FakeClient(timeout_on={"/salaries/old"})
    ok, failures = execute(client, [
        _entry(0, "jobs", "view", "get", "/jobs/ok1", "free"),
        _entry(1, "salary", "delete", "delete", "/salaries/old", "critical"),
        _entry(2, "jobs", "view", "get", "/jobs/ok2", "free"),
    ])
    assert ok == 1
    assert [(f["index"], f["status"], f["mayHaveGoneThrough"]) for f in failures] == [(1, 0, True)]
    assert [c[1] for c in client.calls] == ["/jobs/ok1", "/salaries/old"]
    assert [json.loads(line)["decision"] for line in log.read_text().splitlines()] == [
        "batch_ok", "batch_failed"]


@pytest.mark.parametrize("error, uncertain", [
    (PlandError(429, "Too Many Requests", "slow down", {}), False),
    (PlandError(504, "Gateway Timeout", "", {}), True),
    # a success whose JSON body cannot be read: the write itself went through
    (json.JSONDecodeError("Expecting value", "", 0), True),
])
def test_execute_reports_every_error_and_says_when_it_is_no_refusal(
        monkeypatch, tmp_path, error, uncertain):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")

    class _Raises:
        def delete(self, path, json=None):
            raise error

    ok, failures = execute(_Raises(), [
        _entry(0, "salary", "delete", "delete", "/salaries/old", "critical")])
    assert ok == 0
    assert failures[0]["mayHaveGoneThrough"] is uncertain
    assert failures[0]["detail"]


def _write(tmp_path, entries):
    path = tmp_path / "ops.json"
    path.write_text(json.dumps(entries))
    return str(path)


def test_dry_run_prints_plan_and_never_prompts(tmp_path):
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--dry-run"])
    assert result.exit_code == 0
    assert "1 operations" in result.output
    assert "salary release-using-time-tracking" in result.output


def test_json_dry_run_keeps_stdout_parseable(tmp_path):
    """--json must not have the human plan corrupt the machine-readable stream."""
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(main, ["--json", "batch", "run", "--file", file, "--dry-run"])
    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    assert payload["dry_run"] is True
    assert payload["count"] == 1
    assert payload["risk"] == "critical"
    assert payload["confirmToken"] == "releaseWithTimeTracking"
    # The human still sees the plan before any gate — on stderr, out of the way.
    assert "salary release-using-time-tracking" in result.stderr


def test_json_dry_run_lists_every_request(tmp_path, monkeypatch):
    """An agent has to read what each entry would send, not just how many."""
    monkeypatch.setenv("PLAND_BASE_URL", "https://api.test/v2")
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking",
         "data": {"timeTrackingId": "t"}},
        {"group": "holiday", "command": "delete", "args": ["h1"]},
    ])
    result = CliRunner().invoke(main, ["--json", "batch", "run", "--file", file, "--dry-run"])
    assert result.exit_code == 0
    ops = json.loads(result.stdout)["operations"]
    assert [o["index"] for o in ops] == [0, 1]
    assert ops[0] == {
        "index": 0, "group": "salary", "command": "release-using-time-tracking",
        "risk": "critical", "method": "POST",
        "url": "https://api.test/v2/salaries/releaseWithTimeTracking",
        "path": "/salaries/releaseWithTimeTracking", "params": None,
        "body": {"timeTrackingId": "t"},
    }
    # The path argument has to appear in the URL, or the preview names the wrong record.
    assert ops[1]["url"] == "https://api.test/v2/holidays/h1"
    assert ops[1]["method"] == "DELETE"


def test_json_dry_run_sends_no_request(tmp_path, monkeypatch):
    """A batch preview must not touch the API, whatever the file holds."""
    def _no_client(ctx):  # pragma: no cover - reaching this IS the failure
        raise AssertionError("batch dry run resolved a client")

    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", _no_client)
    file = _write(tmp_path, [
        {"group": "users", "command": "delete", "args": ["u1"]},
        {"group": "salary", "command": "release-using-time-tracking",
         "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(main, ["--json", "batch", "run", "--file", file, "--dry-run"])
    assert result.exit_code == 0


def test_free_only_batch_does_not_prompt(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [{"group": "jobs", "command": "view", "args": ["x1"]}])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 0
    assert client.calls == [("get", "/jobs/x1", None)]


def test_critical_batch_requires_the_token(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    # No TTY under CliRunner: fail-closed, and nothing is sent.
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 2
    assert client.calls == []


def test_yes_flag_does_not_bypass_critical(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--yes"])
    assert result.exit_code == 2
    assert client.calls == []


def test_yes_flag_releases_a_confirm_batch(tmp_path, monkeypatch):
    """--yes must actually reach guard.enforce for the 🟡 tier."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [{"group": "absences", "command": "delete", "args": ["a1"]}])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--yes"])
    assert result.exit_code == 0
    assert client.calls == [("delete", "/absences/a1", None)]


def test_confirm_batch_without_yes_is_fail_closed(tmp_path, monkeypatch):
    """The same file without --yes: no TTY under CliRunner, so nothing is sent."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [{"group": "absences", "command": "delete", "args": ["a1"]}])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 2
    assert client.calls == []


def test_mixed_batch_gates_on_a_critical_entry_that_is_not_first(tmp_path, monkeypatch):
    """The gate is max() over the whole file, not the first entry's risk.

    A free read followed by a 🔴 release must still hit the 🔴 tier, which
    fail-closes without a TTY — so not even the free read is sent.
    """
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["x1"]},
        {"group": "salary", "command": "release-using-time-tracking",
         "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 2
    assert client.calls == []


def test_mixed_batch_without_yes_is_fail_closed_when_confirm_is_not_first(tmp_path, monkeypatch):
    """free + confirm with the confirm last: one 🟡 gate, and it fail-closes."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["x1"]},
        {"group": "absences", "command": "delete", "args": ["a1"]},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 2
    assert client.calls == []


def test_mixed_batch_with_yes_runs_every_entry_when_confirm_is_not_first(tmp_path, monkeypatch):
    """The same file with --yes: one 🟡 gate released, both entries execute."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["x1"]},
        {"group": "absences", "command": "delete", "args": ["a1"]},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--yes"])
    assert result.exit_code == 0
    assert client.calls == [("get", "/jobs/x1", None), ("delete", "/absences/a1", None)]


def test_failure_makes_exit_code_nonzero(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient(fail_on={"/jobs/bad"})
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["ok"]},
        {"group": "jobs", "command": "view", "args": ["bad"]},
    ])
    monkeypatch.setattr("pland_cli.cli._stdout_is_tty", lambda: True)  # the human summary
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 1
    assert "1 failed" in result.output


def _stopped_run(tmp_path, monkeypatch, client, *flags):
    """Six entries on invented records; the client fails at the third, a delete."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    release = {"group": "salary", "command": "release-using-time-tracking",
               "data": {"timeTrackingId": "t"}}
    file = _write(tmp_path, [
        {"group": "salary", "command": "delete", "args": ["111"]}, release,
        {"group": "salary", "command": "delete", "args": ["222"]}, release,
        {"group": "salary", "command": "delete", "args": ["333"]}, release,
    ])
    result = CliRunner().invoke(
        main, [*flags, "batch", "run", "--file", file, "--confirm", "salaries"])
    assert result.exit_code == 1, result.output
    assert [c[1] for c in client.calls] == [
        "/salaries/111", "/salaries/releaseWithTimeTracking", "/salaries/222"]
    return result


def test_json_report_of_a_stopped_run(tmp_path, monkeypatch):
    result = _stopped_run(tmp_path, monkeypatch, _FakeClient(fail_on={"/salaries/222"}), "--json")
    report = json.loads(result.stdout)
    assert (report["succeeded"], report["failed"]) == (2, 1)
    failure = report["failures"][0]
    assert (failure["index"], failure["path"], failure["status"]) == (2, "/salaries/222", 409)
    assert failure["mayHaveGoneThrough"] is False
    assert report["notRun"] == [
        {"index": 3, "group": "salary", "command": "release-using-time-tracking",
         "path": "/salaries/releaseWithTimeTracking"},
        {"index": 4, "group": "salary", "command": "delete", "path": "/salaries/333"},
        {"index": 5, "group": "salary", "command": "release-using-time-tracking",
         "path": "/salaries/releaseWithTimeTracking"},
    ]
    assert "Do not run this file again" in report["hint"]
    assert "may have gone through" not in report["hint"]


def test_text_report_of_a_stopped_run(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.cli._stdout_is_tty", lambda: True)
    result = _stopped_run(tmp_path, monkeypatch, _FakeClient(fail_on={"/salaries/222"}))
    assert "Stopped at the first failure: 2 succeeded, 1 failed, 3 not run" in result.output
    assert "  succeeded: [0] to [1]\n" in result.output
    assert "  failed: [2] salary delete  /salaries/222  409  already exists\n" in result.output
    assert "  not run: [3] to [5]\n" in result.output
    assert "Do not run this file again" in result.output
    assert "may have gone through" not in result.output


@pytest.mark.parametrize("flags", [("--json",), ()])
def test_report_of_an_entry_without_an_answer(tmp_path, monkeypatch, flags):
    monkeypatch.setattr("pland_cli.cli._stdout_is_tty", lambda: True)
    result = _stopped_run(tmp_path, monkeypatch, _FakeClient(timeout_on={"/salaries/222"}), *flags)
    assert "may have gone through" in result.output
    assert "Look the record up before you send it again" in result.output
    if flags:
        assert json.loads(result.stdout)["failures"][0]["mayHaveGoneThrough"] is True
    else:
        assert "[2] salary delete  /salaries/222  no response  timed out" in result.output


def test_report_of_a_complete_run_has_nothing_left_over(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: _FakeClient())
    file = _write(tmp_path, [{"group": "jobs", "command": "view", "args": ["ok"]}])
    result = CliRunner().invoke(main, ["--json", "batch", "run", "--file", file])
    assert result.exit_code == 0
    assert json.loads(result.stdout) == {
        "succeeded": 1, "failed": 0, "failures": [], "notRun": []}


def test_fields_never_project_the_run_report(tmp_path, monkeypatch):
    """With failures the summary is the error report; --fields must not drop it."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient(fail_on={"/jobs/bad"})
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["ok"]},
        {"group": "jobs", "command": "view", "args": ["bad"]},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--fields", "_id"])
    assert result.exit_code == 1
    report = json.loads(result.stdout)
    assert report["succeeded"] == 1 and [f["index"] for f in report["failures"]] == [1]


def test_unknown_command_aborts_before_any_request(tmp_path, monkeypatch):
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["ok"]},
        {"group": "salary", "command": "nope"},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code != 0
    assert client.calls == []


def test_gate_names_the_first_entry_at_the_maximum_risk(tmp_path, monkeypatch):
    """The prompt label and the 🔴 token must name the operation being gated.

    Taking entries[0] instead would still gate at the right tier, but would ask
    the user to type a token for a benign resource while a critical entry rides
    along on that confirmation.
    """
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    seen: dict = {}
    monkeypatch.setattr("pland_cli.core.guard.enforce", lambda **kw: seen.update(kw))
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "jobs", "command": "view", "args": ["x1"]},
        {"group": "absences", "command": "delete", "args": ["a1"]},
        {"group": "salary", "command": "release-using-time-tracking",
         "data": {"timeTrackingId": "t1"}},
        {"group": "salary", "command": "release-using-time-tracking",
         "data": {"timeTrackingId": "t2"}},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file])
    assert result.exit_code == 0
    assert seen["risk"] == "critical"
    assert seen["method"] == "post"
    assert seen["path"] == "/salaries/releaseWithTimeTracking"


def test_confirm_token_runs_the_critical_batch_without_a_tty(tmp_path, monkeypatch):
    """The user gave the go, so the token is passed instead of typed."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(
        main, ["batch", "run", "--file", file, "--confirm", "releaseWithTimeTracking"])
    assert result.exit_code == 0
    assert client.calls == [("post", "/salaries/releaseWithTimeTracking", {"timeTrackingId": "t"})]


def test_a_wrong_confirm_token_sends_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    client = _FakeClient()
    import pland_cli.enrichment.batch as batch_mod
    monkeypatch.setattr(batch_mod, "get_client", lambda ctx: client)
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--confirm", "jobs"])
    assert result.exit_code == 2
    assert client.calls == []


def test_the_plan_names_the_token_to_pass(tmp_path, monkeypatch):
    """--dry-run has to tell the caller which token the real run expects."""
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    file = _write(tmp_path, [
        {"group": "salary", "command": "release-using-time-tracking", "data": {"timeTrackingId": "t"}},
    ])
    monkeypatch.setattr("pland_cli.cli._stdout_is_tty", lambda: True)  # the human plan
    result = CliRunner().invoke(main, ["batch", "run", "--file", file, "--dry-run"])
    assert result.exit_code == 0
    assert "--confirm releaseWithTimeTracking" in result.output


@respx.mock
@pytest.mark.parametrize("group, command, args, data", [
    ("activity-types", "list", [], None),
    ("activity-types", "create", [], {"name": "n"}),
    ("activity-types", "update", ["a1"], {"name": "n"}),
    ("jobs", "set-notification-mute", [], {"muted": True}),
    # a DELETE takes --data since 0.8.0; batch must send what its preview shows
    ("activity-types", "delete", ["a1"], {"reason": "r"}),
])
def test_batch_sends_the_body_its_dry_run_shows(tmp_path, monkeypatch, group, command, args, data):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.setenv("PLAND_BASE_URL", "https://api.test/v2")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr("pland_cli.core.guard._audit_path", lambda: tmp_path / "a.jsonl")
    entry = {"group": group, "command": command, "args": args}
    if data is not None:
        entry["data"] = data
    file = _write(tmp_path, [entry])
    dry = CliRunner().invoke(main, ["--json", "batch", "run", "--file", file, "--dry-run"])
    preview = json.loads(dry.stdout)["operations"][0]
    route = respx.route(method=preview["method"], url=preview["url"]).mock(
        return_value=httpx.Response(200, json={}))
    result = CliRunner().invoke(main, ["--json", "batch", "run", "--file", file])
    assert result.exit_code == 0, result.output
    sent = route.calls.last.request.content
    assert (json.loads(sent) if sent else None) == preview["body"]
    assert preview["body"] == data
