import json
import re

from click.testing import CliRunner

from pland_cli.cli import main

DESCRIBE_KEYS = ["group", "command", "method", "path", "risk", "source", "verified", "summary",
                 "description", "path_params", "query_params", "body_fields", "response_fields",
                 "example"]


def _describe(*args: str) -> dict:
    result = CliRunner().invoke(main, ["describe", *args])
    assert result.exit_code == 0, result.output
    return json.loads(result.stdout)


def _help(*args: str) -> str:
    """--help with Click's line wrapping undone."""
    result = CliRunner().invoke(main, [*args, "--help"])
    assert result.exit_code == 0, result.output
    return " ".join(result.output.split())


def test_schema_resolves_definition():
    result = CliRunner().invoke(main, ["--json", "schema", "Absence"])
    assert result.exit_code == 0
    assert "properties" in result.output or "Absence" in result.output


def test_describe_lists_params():
    result = CliRunner().invoke(main, ["--json", "describe", "absences", "list"])
    assert result.exit_code == 0
    assert "method" in result.output.lower()


def test_describe_full_shape():
    d = _describe("invoice", "list")

    assert list(d) == DESCRIBE_KEYS
    assert (d["method"], d["path"], d["risk"], d["source"]) == ("get", "/invoices/", "free", "legacy")
    sort = next(p for p in d["query_params"] if p["name"] == "sort")
    assert sort["type"] == "sort"
    assert {"field", "-field", "field:desc"} <= set(sort["formats"])
    by_tag = next(p for p in d["query_params"] if p["name"] == "objectIdsByTag")
    assert by_tag["flags"] == ["--object-ids-by-tag", "--objectIdsByTag"]
    assert by_tag["required"] is False
    # a list response: the keys of one item, the names --fields takes
    assert {"_id", "customerId", "documentNumber"} <= set(d["response_fields"])
    assert d["example"] == "pland invoice list"


def test_describe_timestamp_and_required_params():
    d = _describe("users", "get-self-salaries")

    to = next(p for p in d["query_params"] if p["name"] == "to")
    assert (to["type"], to["required"]) == ("timestamp", True)
    assert "epoch ms" in to["formats"]
    assert d["example"] == "pland users get-self-salaries --from <from> --to <to>"


def test_describe_discovered_shows_verified():
    d = _describe("users", "get-past-contract-versions")

    assert d["source"] == "discovered"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", d["verified"])
    assert [p["name"] for p in d["path_params"]] == ["id"]
    assert d["example"] == "pland users get-past-contract-versions <ID>"


def test_describe_shows_body_without_server_set_fields():
    d = _describe("invoice", "create")

    names = {f["name"] for f in d["body_fields"]}
    assert {"customerId", "positions", "invoiceType"} <= names
    assert not names & {"_id", "companyId", "number", "status", "documentUrl"}
    assert {"name": "customerId", "type": "string", "required": True} in d["body_fields"]
    assert d["example"].startswith("pland invoice create --data '{")
    assert '"customerId": "<string>"' in d["example"]


def test_describe_one_of_body():
    d = _describe("offers", "generate-zip")

    assert [f["name"] for f in d["body_fields"]] == ["fakturaDocumentIds", "from", "to"]


def test_describe_resolves_aliases_and_the_get_twin():
    assert _describe("tours", "list") == _describe("wrappers", "list")
    assert _describe("objects", "list")["group"] == "customer-objects"
    assert _describe("users", "get")["command"] == "get-by-id"
    assert _describe("absences", "get-by-id")["command"] == "get"


def test_describe_unknown_command_fails():
    result = CliRunner().invoke(main, ["describe", "invoice", "no-such-command"])
    assert result.exit_code == 2


def test_describe_enriched_omits_global_options():
    d = _describe("absences", "in-range")

    assert d["source"] == "enriched"
    assert "method" not in d and "path" not in d
    names = [o["name"] for o in d["options"]]
    assert "frm" in names
    assert "json" not in names and "profile" not in names
    frm = next(o for o in d["options"] if o["name"] == "frm")
    assert "--from" in frm["flags"]
    assert d["risk"] == "free"
    assert d["example"].startswith("pland absences in-range ")


def test_help_shows_source_line():
    assert "Source: documented by pland until 2026-11, still served" in _help("invoice", "list")
    assert "Source: documented by pland" in _help("absences", "list")
    assert re.search(r"Source: inferred from the pland dashboard, verified \d{4}-\d{2}-\d{2}",
                     _help("users", "get-past-contract-versions"))


def test_one_of_body_help_points_to_describe():
    help_text = _help("pay-types", "update")

    assert "Body fields (--data JSON):" in help_text
    assert "Full schema: pland describe pay-types update" in help_text
