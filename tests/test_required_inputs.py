"""Required inputs are known and checked before the request (0.8.0 Task 9)."""
import json

import click
import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli._codegen.extract import Operation, extract_operations
from pland_cli._codegen.render import _group_var, render_command
from pland_cli._codegen.runtime import missing_param_hint, run_operation
from pland_cli._codegen.spec import apply_overlay
from pland_cli.cli import main
from pland_cli.core.client import PlandClient
from pland_cli.core.config import Config
from pland_cli.utils import output

PROD = "https://cloud-api.pland.app/v2"


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr(output, "USE_JSON", False)


def _flat(text: str) -> str:
    """Help text with Click's line wrapping undone."""
    return " ".join(text.split())


def test_required_params_overlay_sets_and_adds():
    spec = {"paths": {
        "/a/": {"get": {"parameters": [
            {"name": "from", "in": "query", "schema": {"type": "integer"}},
            {"name": "limit", "in": "query", "required": True, "schema": {"type": "integer"}},
        ]}},
        "/b/": {"get": {}},
    }}
    overlay = {"required_params": {
        "/a/": {"get": {"from": True, "limit": False}},
        "/b/": {"get": {"from": True, "fieldKey": True}},
    }}

    paths = apply_overlay(spec, overlay)["paths"]

    a = {p["name"]: p for p in paths["/a/"]["get"]["parameters"]}
    assert a["from"]["required"] is True
    assert a["limit"]["required"] is False
    b = {p["name"]: p for p in paths["/b/"]["get"]["parameters"]}
    # A missing param takes the schema of the first same-named one elsewhere ...
    assert b["from"] == {"name": "from", "in": "query", "required": True,
                         "schema": {"type": "integer"}}
    # ... else a plain string.
    assert b["fieldKey"] == {"name": "fieldKey", "in": "query", "required": True,
                             "schema": {"type": "string"}}


@respx.mock
def test_required_option_missing_sends_nothing():
    route = respx.get(f"{PROD}/users/self/salaries").mock(return_value=httpx.Response(200, json=[]))

    result = CliRunner().invoke(main, ["users", "get-self-salaries", "--to", "1767225599000"])

    assert result.exit_code == 2
    assert "Missing option '--from'" in result.output
    assert not route.called


def test_body_fields_in_help():
    result = CliRunner().invoke(main, ["invoice", "create", "--help"])

    assert result.exit_code == 0, result.output
    help_text = _flat(result.output)
    assert "Body fields (--data JSON):" in help_text
    assert "customerId (string, required)" in help_text
    assert "Full schema: pland schema Invoice" in help_text


def test_body_fields_resolve_refs_and_merge_all_of():
    spec = {
        "paths": {"/x/": {"post": {"tags": ["X"], "operationId": "createX", "requestBody": {
            "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Child"}}}}}}},
        "components": {"schemas": {
            "Base": {"required": ["name"], "properties": {
                "name": {"type": "string"}, "address": {"$ref": "#/components/schemas/Address"}}},
            "Child": {"required": ["kind", "ghost"], "allOf": [
                {"$ref": "#/components/schemas/Base"},
                {"properties": {"kind": {"type": "string", "enum": ["a"]}, "count": {"type": "integer"}}},
            ]},
            "Address": {"type": "object"},
        }},
    }

    (op,) = extract_operations(spec)

    assert op.body_schema == "Child"
    assert op.body_fields == [
        ("name", "string", True),
        ("address", "Address", False),
        ("kind", "string", True),
        ("count", "integer", False),
        # required but undocumented: still listed, an agent has to send it
        ("ghost", "any", True),
    ]


def _body_op(schema: dict, schemas: dict) -> Operation:
    spec = {"paths": {"/x/": {"post": {"tags": ["X"], "operationId": "createX", "requestBody": {
        "content": {"application/json": {"schema": schema}}}}}},
        "components": {"schemas": schemas}}
    (op,) = extract_operations(spec)
    return op


def test_body_fields_drop_server_set_fields():
    schemas = {
        "Entity": {"properties": {"_id": {"type": "string"}, "number": {"type": "integer"},
                                  "companyId": {"type": "string"}, "status": {"type": "object"}}},
        "Thing": {"required": ["_id", "name"], "allOf": [
            {"$ref": "#/components/schemas/Entity"},
            {"properties": {"name": {"type": "string"}, "__v": {"type": "integer"},
                            "createdAt": {"type": "string"}, "documentUrl": {"type": "string"},
                            "slug": {"type": "string", "readOnly": True},
                            # declared by the record itself: a real input (pay types need it)
                            "number": {"type": "integer"}}},
        ]},
    }

    op = _body_op({"$ref": "#/components/schemas/Thing"}, schemas)

    assert op.body_fields == [("name", "string", True), ("number", "integer", False)]


def test_body_fields_keep_server_names_outside_a_record():
    # pland-products activate: companyId is the target company, not the caller's own
    op = _body_op({"properties": {"companyId": {"type": "string"},
                                  "status": {"type": "string"}}}, {})

    assert op.body_fields == [("companyId", "string", False), ("status", "string", False)]


def test_one_of_body_lists_the_union_of_its_variants():
    schemas = {"A": {"required": ["kind", "a"], "properties": {
        "kind": {"type": "string"}, "a": {"type": "integer"}}}}
    op = _body_op({"oneOf": [
        {"$ref": "#/components/schemas/A"},
        {"required": ["kind"], "properties": {"kind": {"type": "string"}, "b": {"type": "string"}}},
    ]}, schemas)

    # required only where every variant requires it
    assert op.body_fields == [("kind", "string", True), ("a", "integer", False),
                              ("b", "string", False)]
    assert op.body_schema is None


def test_response_fields_of_an_object_and_of_a_list():
    item = {"properties": {"_id": {"type": "string"}, "name": {"type": "string"}}}
    spec = {"paths": {"/x/": {
        "get": {"tags": ["X"], "operationId": "listX", "responses": {"200": {"content": {
            "application/json": {"schema": {"type": "array", "items": item}}}}}},
        "post": {"tags": ["X"], "operationId": "createX", "responses": {"201": {"content": {
            "application/json": {"schema": item}}}}},
    }}}

    listed, created = extract_operations(spec)

    assert listed.response_fields == created.response_fields == ["_id", "name"]


def test_body_fields_docstring_lists_required_first_and_caps_at_25():
    fields = [(f"f{i}", "string", False) for i in range(30)] + [("customerId", "string", True)]
    op = Operation(operation_id="createX", tag="Invoice", method="post", path="/invoices/",
                   group="invoice", command="create", summary="Create", has_json_body=True,
                   body_fields=fields)

    code = render_command(op)

    assert "Body fields (--data JSON): customerId (string, required), f0 (string), " in code
    assert "f23 (string), … and 6 more\n\n    Full schema: pland describe invoice create" in code
    assert "f24 (string)" not in code


def _body_help(op):
    """--help of a rendered command, wrapping undone."""
    namespace = {"click": click}
    exec(f'@click.group("g")\ndef {_group_var(op.group)}():\n    pass\n' + render_command(op),
         namespace)
    result = CliRunner().invoke(namespace[_group_var(op.group)], [op.command, "--help"])
    assert result.exit_code == 0, result.output
    return _flat(result.output)


def test_a_named_body_points_to_its_schema():
    op = Operation(operation_id="createX", tag="Absences", method="post", path="/absences/",
                   group="absences", command="create", summary="Create", has_json_body=True,
                   body_fields=[("userId", "string", True)], body_schema="Absence")

    help_text = _body_help(op)

    assert "Body fields (--data JSON): userId (string, required)" in help_text
    assert "Full schema: pland schema Absence" in help_text
    assert "pland describe" not in help_text


def test_an_inline_body_points_to_describe():
    op = Operation(operation_id="createX", tag="Absences", method="post", path="/absences/",
                   group="absences", command="create", summary="Create", has_json_body=True,
                   body_fields=[("ids", "array", True)])

    help_text = _body_help(op)

    assert "Body fields (--data JSON): ids (array, required)" in help_text
    assert "Full schema: pland describe absences create" in help_text


def test_required_query_param_renders_required_option():
    op = Operation(operation_id="getX", tag="Users", method="get", path="/users/self/salaries",
                   group="users", command="get-self-salaries", summary="",
                   query_params=[{"name": "from", "in": "query", "required": True},
                                 {"name": "limit", "in": "query"}])

    code = render_command(op)

    assert '"--from", "from_", required=True, help=' in code
    assert '"--limit", "limit", default=None, help=' in code


def test_missing_param_hint_query_and_body():
    detail = "Missing parameters. Required parameters are: dateFrom, to, customerId"

    assert missing_param_hint(detail, ["dateFrom", "to", "limit"], has_body=True) == (
        "Pass --date-from … --to …; Add to --data: customerId")
    assert missing_param_hint(detail, ["dateFrom"], has_body=False) == "Pass --date-from …"
    assert missing_param_hint(detail, [], has_body=True) == (
        "Add to --data: dateFrom, to, customerId")
    assert missing_param_hint(detail, [], has_body=False) is None
    assert missing_param_hint("Failed to parse Id: x", ["dateFrom"], has_body=True) is None


def test_run_operation_appends_the_hint_to_the_error(capsys):
    def handler(request):
        return httpx.Response(400, json={"message": "Bad Request", "errors": [
            {"message": "Missing parameters. Required parameters are: from, positions"}]})

    cfg = Config(base_url="https://api.test/v2", api_key="k", profile="prod")
    ctx = click.Context(click.Command("x"))
    ctx.obj = {"as_json": True, "client": PlandClient(cfg, transport=httpx.MockTransport(handler))}

    with pytest.raises(SystemExit):
        run_operation(ctx, method="post", path="/invoices/", query={"from": None},
                      extra_params=None, data="{}", file_=None, output=None, has_body=True)

    err = json.loads(capsys.readouterr().err)["error"]
    assert err["detail"].startswith("Missing parameters. Required parameters are: from, positions")
    assert err["detail"].endswith("Pass --from …; Add to --data: positions")
