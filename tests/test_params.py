"""Natural dates and sort orders on generated options (0.8.0 Task 10)."""
import json
from datetime import datetime, timedelta, timezone

import click
import httpx
import pytest
import respx
from click.testing import CliRunner

from pland_cli._codegen.params import Sort, Timestamp
from pland_cli._codegen.render import timestamp_kind
from pland_cli.cli import main
from pland_cli.utils import output

PROD = "https://cloud-api.pland.app/v2"
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def _ms(iso: str) -> int:
    return (datetime.fromisoformat(iso) - EPOCH) // timedelta(milliseconds=1)


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("PLAND_API_KEY", "k")
    monkeypatch.delenv("PLAND_PROFILE", raising=False)
    monkeypatch.delenv("PLAND_BASE_URL", raising=False)
    monkeypatch.setattr("pland_cli.core.config.CONFIG_PATH", tmp_path / "none.toml")
    monkeypatch.setattr(output, "USE_JSON", False)


def test_timestamp_bare_date_lower():
    assert Timestamp().convert("2026-12-01", None, None) == _ms("2026-12-01T00:00:00+01:00")


def test_timestamp_upper_end_of_day():
    assert (Timestamp(upper=True).convert("2026-12-01", None, None)
            == _ms("2026-12-01T23:59:59.999+01:00"))
    assert (Timestamp(upper=True).convert("9999-12-31", None, None)
            == _ms("9999-12-31T23:59:59.999+01:00"))


def test_timestamp_iso_offset_honoured():
    ts = Timestamp(upper=True)
    assert ts.convert("2026-12-01T08:30:00+05:00", None, None) == _ms("2026-12-01T03:30:00+00:00")
    # Naive is Berlin; a datetime is exact, never stretched to the end of the day.
    assert ts.convert("2026-07-01T08:30", None, None) == _ms("2026-07-01T08:30:00+02:00")


def test_timestamp_epoch_passthrough():
    assert Timestamp().convert("1764543600000", None, None) == 1764543600000
    assert Timestamp(upper=True).convert(1764543600000, None, None) == 1764543600000


# The last two are out of range: year 10000, and more digits than int() parses.
@pytest.mark.parametrize("value", ["yesterday", "2026-02-30", "01.12.2026", "",
                                   "10000-01-01T00:00", pytest.param("9" * 5000, id="5000-digits")])
def test_timestamp_rejects_garbage(value):
    with pytest.raises(click.BadParameter) as exc:
        Timestamp().convert(value, None, None)
    assert "epoch ms, YYYY-MM-DD or ISO datetime" in str(exc.value)


def test_sort_variants():
    sort = Sort()
    assert sort.convert("issuedOn", None, None) == '{"by": "issuedOn", "direction": 1}'
    assert sort.convert("-issuedOn", None, None) == '{"by": "issuedOn", "direction": -1}'
    assert sort.convert("name:asc", None, None) == '{"by": "name", "direction": 1}'
    assert sort.convert("name:desc", None, None) == '{"by": "name", "direction": -1}'
    raw = '{"by":"number","direction":-1}'
    assert sort.convert(raw, None, None) == raw


@pytest.mark.parametrize("value", ["{not json", "name:1", "-", ""])
def test_sort_rejects_unknown_forms(value):
    with pytest.raises(click.BadParameter):
        Sort().convert(value, None, None)


def test_timestamp_kind():
    def kind(name, type_="integer", description=""):
        return timestamp_kind({"name": name, "schema": {"type": type_},
                               "description": description})

    assert kind("from") == "lower"
    assert kind("dtEndFrom") == "lower"
    assert kind("dtStartTo") == "upper"
    assert kind("timeEnd") == "upper"
    assert kind("asOf", description="Date (epoch milliseconds)") == "lower"
    assert kind("limit") is None
    assert kind("timeToAdd", description="Minutes to add") is None
    assert kind("to", type_="string") is None


def test_timestamp_option_help_names_the_forms():
    result = CliRunner().invoke(main, ["users", "get-self-salaries", "--help"])

    assert result.exit_code == 0, result.output
    assert "Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin)." in " ".join(
        result.output.split())


def test_out_of_range_timestamp_is_a_usage_error():
    result = CliRunner().invoke(main, ["users", "get-self-salaries",
                                       "--from", "2026-01-01", "--to", "10000-01-01T00:00"])

    assert result.exit_code == 2, result.output
    assert isinstance(result.exception, SystemExit)
    assert "Traceback" not in result.output
    assert "epoch ms, YYYY-MM-DD or ISO datetime" in result.output


@respx.mock
def test_invoice_list_natural_sort():
    route = respx.get(f"{PROD}/invoices/").mock(return_value=httpx.Response(200, json=[]))

    result = CliRunner().invoke(main, ["invoice", "list", "--sort", "-issuedOn"])

    assert result.exit_code == 0, result.output
    assert json.loads(route.calls.last.request.url.params["sort"]) == {
        "by": "issuedOn", "direction": -1}


@respx.mock
def test_natural_dates_reach_the_query_as_epoch_ms():
    route = respx.get(f"{PROD}/users/self/salaries").mock(
        return_value=httpx.Response(200, json=[]))

    result = CliRunner().invoke(main, ["users", "get-self-salaries",
                                       "--from", "2026-03-01", "--to", "2026-03-29"])

    assert result.exit_code == 0, result.output
    params = route.calls.last.request.url.params
    assert params["from"] == str(_ms("2026-03-01T00:00:00+01:00"))
    assert params["to"] == str(_ms("2026-03-29T23:59:59.999+02:00"))


@respx.mock
def test_referenced_integer_filters_take_natural_dates():
    """absences list's dtStartTo is a $ref to an integer schema; it converts too."""
    route = respx.get(f"{PROD}/absences/").mock(return_value=httpx.Response(200, json=[]))

    result = CliRunner().invoke(main, ["absences", "list", "--dt-start-to", "2026-10-25"])

    assert result.exit_code == 0, result.output
    assert route.calls.last.request.url.params["dtStartTo"] == str(
        _ms("2026-10-25T23:59:59.999+01:00"))
