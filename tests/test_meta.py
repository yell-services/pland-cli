import json

from click.testing import CliRunner

from pland_cli.cli import main


def test_schema_resolves_definition():
    result = CliRunner().invoke(main, ["--json", "schema", "Absence"])
    assert result.exit_code == 0
    assert "properties" in result.output or "Absence" in result.output


def test_describe_lists_params():
    result = CliRunner().invoke(main, ["--json", "describe", "absences", "list"])
    assert result.exit_code == 0
    assert "method" in result.output.lower()


def test_describe_enriched_omits_global_options():
    result = CliRunner().invoke(main, ["describe", "absences", "in-range"])
    assert result.exit_code == 0
    options = json.loads(result.stdout)["options"]
    assert "frm" in options
    assert "json" not in options and "profile" not in options
