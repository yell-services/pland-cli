import json

import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli._codegen.extract import Operation
from pland_cli._codegen.render import _group_var, render_command


def _op(**kw):
    base = dict(operation_id="x", tag="Absences", method="get", path="/absences/",
               group="absences", command="list", summary="List", path_params=[],
               query_params=[], has_json_body=False, is_multipart=False,
               returns_binary=False)
    base.update(kw)
    return Operation(**base)


def test_get_with_query_param_renders_option():
    op = _op(query_params=[{"name": "limit", "schema": {"type": "integer"}, "description": "Max"}])
    code = render_command(op)
    assert '@absences_group.command("list")' in code
    assert '@click.option("--limit"' in code
    # Thin generated command delegates dispatch to run_operation; the rendered
    # text carries the method, the actual client.get(...) lives in runtime.py.
    assert "method='get'" in code


def test_path_param_renders_argument():
    op = _op(command="get", path="/absences/{id}", path_params=[{"name": "id"}])
    code = render_command(op)
    assert '@click.argument("ID")' in code


def test_post_json_body_renders_data_option():
    op = _op(command="create", method="post", path="/absences/", has_json_body=True)
    code = render_command(op)
    assert '@click.option("--data"' in code
    assert "method='post'" in code


def test_multipart_renders_file_option():
    op = _op(command="create", method="post", path="/documents/", is_multipart=True)
    code = render_command(op)
    assert '@click.option("--file"' in code
    # Multipart wiring: the file option value is passed through to run_operation
    # as file_=...; the files={...} httpx call itself lives in runtime.py.
    assert "file_=file_" in code


def test_binary_renders_output_option():
    op = _op(command="export-rows", path="/salaries/export-rows", returns_binary=True)
    code = render_command(op)
    assert '@click.option("--output"' in code


def test_write_method_renders_dry_run():
    op = _op(command="create", method="post", path="/absences/", has_json_body=True)
    code = render_command(op)
    assert '@click.option("--dry-run"' in code
    assert "dry_run=dry_run" in code


def test_get_has_no_dry_run():
    op = _op(query_params=[{"name": "limit", "schema": {"type": "integer"}}])
    code = render_command(op)
    assert "--dry-run" not in code


def test_list_get_renders_all_flag_and_fetch_all():
    # Collection GET (no path params, not binary) gets the pagination flag and
    # threads fetch_all into run_operation so --all pages through everything.
    op = _op(query_params=[{"name": "limit", "schema": {"type": "integer"}}])
    code = render_command(op)
    assert '@click.option("--all", "fetch_all"' in code
    assert "fetch_all=fetch_all" in code


def test_item_get_has_no_all_flag():
    # Item endpoints (an {id} path param) must NOT expose --all.
    op = _op(command="get", path="/absences/{id}", path_params=[{"name": "id"}])
    code = render_command(op)
    assert '"--all"' not in code
    assert "fetch_all=False" in code


def test_binary_get_has_no_all_flag():
    # Binary downloads aren't paginated lists → no --all.
    op = _op(command="export-rows", path="/salaries/export-rows", returns_binary=True)
    code = render_command(op)
    assert '"--all"' not in code
    assert "fetch_all=False" in code


def test_write_method_has_no_all_flag():
    op = _op(command="create", method="post", path="/absences/", has_json_body=True)
    code = render_command(op)
    assert '"--all"' not in code
    assert "fetch_all=False" in code


def test_python_keyword_query_param_renders_compilable_code():
    # "from" is a real API query-param name in 23 operations and a Python
    # keyword → the rendered Python variable must be escaped (from_), otherwise
    # the generated module is a SyntaxError on import.
    op = _op(query_params=[{"name": "from", "schema": {"type": "string"}}])
    code = render_command(op)
    # (a) the rendered command must compile (wrap it in a real group so the
    #     decorator resolves to render.py's actual _group_var name).
    src = (
        'import click\n'
        f'@click.group("g")\ndef {_group_var(op.group)}():\n    pass\n'
        + code
    )
    compile(src, "x", "exec")  # raises SyntaxError if the keyword leaks through
    # (b) the escaped Python variable is used.
    assert "from_" in code
    # (c) the real API query-param name is preserved as the dict KEY.
    assert '"from":' in code


# --- Task 8: Generator embeds --yes, risk=, draftable= -----------------------

def test_render_embeds_risk_and_yes_flag():
    # delete /salaries/{id} -> critical, gets a --yes flag + assume_yes threading.
    code = render_command(
        _op(method="delete", path="/salaries/{id}", tag="Salary",
            command="delete", group="salary", path_params=[{"name": "id"}])
    )
    assert 'risk="critical"' in code
    assert '"--yes"' in code and "assume_yes" in code


def test_render_marks_draftable_delete():
    code = render_command(
        _op(method="delete", path="/invoices/{id}", tag="Invoice",
            command="delete", group="invoice", path_params=[{"name": "id"}])
    )
    assert 'draftable="Invoice"' in code


def test_render_get_has_no_yes_flag():
    code = render_command(
        _op(method="get", path="/salaries/{id}", tag="Salary",
            command="get", group="salary", path_params=[{"name": "id"}])
    )
    assert "--yes" not in code
    assert 'risk="free"' in code


# --- Task 10: risk marker (🟡/🔴) in short_help ------------------------------

def test_render_help_shows_risk_marker():
    # critical -> 🔴 marker in short_help
    code = render_command(
        _op(method="delete", path="/salaries/{id}", tag="Salary",
            command="delete", group="salary", path_params=[{"name": "id"}])
    )
    assert 'short_help=' in code and '🔴' in code
    # confirm -> 🟡 marker in short_help
    code2 = render_command(
        _op(method="delete", path="/documents/{id}", tag="Documents",
            command="delete", group="documents", path_params=[{"name": "id"}])
    )
    assert '🟡' in code2


def test_render_free_has_no_risk_marker():
    # free (e.g. a GET) stays unmarked: no marker, no short_help override.
    code = render_command(
        _op(method="get", path="/salaries/{id}", tag="Salary",
            command="get", group="salary", path_params=[{"name": "id"}])
    )
    assert "🟡" not in code and "🔴" not in code


def test_render_keeps_quotes_and_emoji_literal():
    """Help texts containing " must survive as valid JSON, emojis as UTF-8.

    Ein blindes " -> ' machte JSON-Beispiele im Hilfetext unbrauchbar; ein
    json.dumps without ensure_ascii=False escapes the risk emojis into surrogate
    pairs, which blow up with UnicodeEncodeError when the file is written.
    """
    code = render_command(
        _op(method="get", path="/invoices/", tag="Invoice", command="list",
            group="invoice",
            query_params=[{"name": "sort", "description": 'JSON: {"by":"_id"}'}])
    )
    assert 'help="JSON: {\\"by\\":\\"_id\\"}"' in code
    compile(code, "gen.py", "exec")

    marked = render_command(
        _op(method="delete", path="/salaries/{id}", tag="Salary",
            command="delete", group="salary", path_params=[{"name": "id"}])
    )
    assert "🔴" in marked and "\\ud83d" not in marked
    marked.encode("utf-8")  # Surrogate -> UnicodeEncodeError


def test_a_write_command_offers_the_confirm_token_flag():
    """The same non-interactive path as `batch run`, for a single write."""
    op = _op(method="delete", path="/salaries/{id}", group="salary", command="delete")
    code = render_command(op)
    assert '"--confirm"' in code
    assert "confirm_token=confirm_token" in code


def test_a_read_command_has_no_confirm_flag():
    op = _op(method="get", path="/salaries/{id}", group="salary", command="view")
    assert '"--confirm"' not in render_command(op)


def test_a_get_that_deletes_is_gated_like_a_write():
    """pland's dashboard deletes every banking integration with a GET.

    Rendered as free, that would be an unguarded 🔴 action behind a read-looking
    command, so such a GET goes through classify() and gets the write gate.
    """
    op = _op(method="get", path="/integrations/banking/deleteAllBankingIntegrations",
             tag="Banking", group="banking", command="delete-all-integrations")
    code = render_command(op)
    assert 'risk="critical"' in code and "🔴" in code
    assert '"--dry-run"' in code and "dry_run=dry_run" in code
    assert '"--yes"' in code and "assume_yes=assume_yes" in code
    assert '"--confirm"' in code and "confirm_token=confirm_token" in code
    assert '"--all"' not in code


def test_path_and_query_parameter_of_the_same_name_both_reach_the_request(monkeypatch):
    """DELETE /emailAccounts/{id}/signature: account id in the path, signature id as ?id=.

    The CLI keeps argument ID and option --id; the two need distinct Python names.
    """
    import click
    from click.testing import CliRunner

    from pland_cli._codegen import runtime

    op = _op(method="delete", path="/emailAccounts/{id}/signature", tag="Email Accounts",
             group="email-accounts", command="delete-signature",
             path_params=[{"name": "id"}],
             query_params=[{"name": "id", "schema": {"type": "string"}}])
    code = render_command(op)
    assert '@click.argument("ID")' in code and '@click.option("--id"' in code

    namespace = {"click": click}
    exec(f'@click.group("g")\ndef {_group_var(op.group)}():\n    pass\n' + code, namespace)
    seen = {}
    monkeypatch.setattr(runtime, "run_operation", lambda ctx, **kw: seen.update(kw))
    result = CliRunner().invoke(namespace[_group_var(op.group)],
                                ["delete-signature", "ACCOUNT", "--id", "SIGNATURE"])
    assert result.exit_code == 0, result.output
    assert seen["path"] == "/emailAccounts/ACCOUNT/signature"
    assert seen["query"] == {"id": "SIGNATURE"}


def test_a_write_without_a_documented_body_still_offers_data():
    """Many dashboard routes have no known body fields; --data must still reach them."""
    op = _op(method="patch", path="/wrappers/{id}", tag="Wrappers", group="wrappers",
             command="update", path_params=[{"name": "id"}])
    code = render_command(op)
    assert '@click.option("--data"' in code and "data=data" in code


# --- 0.8.0 Task 8: both spellings for options --------------------------------

PROD = "https://cloud-api.pland.app/v2"


def _cli_env(monkeypatch, tmp_path):
    from pland_cli.utils import output

    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr(output, "USE_JSON", False)


def test_option_flags_kebab_first():
    from pland_cli._codegen.render import option_flags

    assert option_flags("documentNumber") == ["--document-number", "--documentNumber"]
    assert option_flags("limit") == ["--limit"]


@pytest.mark.parametrize("flag", ["--document-number", "--documentNumber"])
def test_generated_command_accepts_both_spellings(flag, monkeypatch, tmp_path):
    from pland_cli.cli import main

    _cli_env(monkeypatch, tmp_path)
    with respx.mock:
        route = respx.get(f"{PROD}/invoices/").mock(return_value=httpx.Response(200, json=[]))
        result = CliRunner().invoke(main, ["invoice", "list", flag, "X"])
    assert result.exit_code == 0, result.output
    assert route.calls.last.request.url.params["documentNumber"] == "X"


def test_referenced_schemas_never_narrow_accepted_values():
    """A resolved $ref types timestamps and booleans, but enums and numbers stay text."""
    op = _op(query_params=[
        {"name": "absenceType", "schema": {"type": "string", "enum": ["open", "approved"]},
         "from_ref": True},
        {"name": "documentNumber", "schema": {"type": "integer"}, "from_ref": True},
        {"name": "wasRead", "schema": {"type": "boolean"}, "from_ref": True},
        {"name": "status", "schema": {"type": "string", "enum": ["a", "b"]}},
    ])
    lines = {line.split('"')[1]: line for line in render_command(op).splitlines()
             if line.startswith("@click.option(")}

    assert "type=" not in lines["--absence-type"]
    assert 'help="Allowed: open, approved."' in lines["--absence-type"]
    assert "type=" not in lines["--document-number"]
    assert "type=bool" in lines["--was-read"]
    assert 'type=click.Choice(["a", "b"])' in lines["--status"]  # inline enums as in 0.7.2


@pytest.mark.parametrize("args, name, value", [
    (["absences", "list", "--absence-type", "pending-review"], "absenceType", "pending-review"),
    (["invoice", "list", "--document-number", "RE-1"], "documentNumber", "RE-1"),
])
def test_referenced_filters_send_values_outside_the_spec_unchanged(
        args, name, value, monkeypatch, tmp_path):
    from pland_cli.cli import main

    _cli_env(monkeypatch, tmp_path)
    with respx.mock:
        route = respx.get(url__startswith=f"{PROD}/{args[0]}").mock(
            return_value=httpx.Response(200, json=[]))
        result = CliRunner().invoke(main, args)
    assert result.exit_code == 0, result.output
    assert route.calls.last.request.url.params[name] == value


def test_help_shows_the_kebab_form_first():
    from pland_cli.cli import main

    result = CliRunner().invoke(main, ["invoice", "list", "--help"])
    assert "--document-number, --documentNumber" in result.output


def test_flag_collision_raises():
    op = _op(query_params=[{"name": "customerId"}, {"name": "customer_id"}])
    with pytest.raises(ValueError, match="flag collision in absences list: --customer-id"):
        render_command(op)


def test_reserved_flag_raises():
    op = _op(query_params=[{"name": "fields"}])
    with pytest.raises(ValueError, match="flag collision in absences list: --fields"):
        render_command(op)



@pytest.mark.parametrize("extra", [["--yes"], ["--confirm", "X"], ["--yes", "--confirm", "X"]])
def test_a_free_write_accepts_a_no_op_yes_and_confirm(extra, monkeypatch, tmp_path):
    """Agents pass --yes to free writes out of habit; it must not fail the call."""
    from pland_cli.cli import main

    _cli_env(monkeypatch, tmp_path)
    with respx.mock:
        route = respx.post(f"{PROD}/jobs/v2").mock(return_value=httpx.Response(200, json={}))
        result = CliRunner().invoke(main, ["jobs", "create", "--data", '{"a":1}', *extra])
    assert result.exit_code == 0, result.output
    request = route.calls.last.request
    assert json.loads(request.content) == {"a": 1}
    assert not request.url.params


def test_the_no_op_yes_and_confirm_stay_out_of_help():
    from pland_cli.cli import main

    result = CliRunner().invoke(main, ["jobs", "create", "--help"])
    assert result.exit_code == 0
    assert "--yes" not in result.output and "--confirm" not in result.output


def test_a_read_has_no_yes_or_confirm():
    code = render_command(_op(query_params=[{"name": "limit"}]))
    assert '"--yes"' not in code and '"--confirm"' not in code
