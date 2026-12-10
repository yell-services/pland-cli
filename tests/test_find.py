import json

from click.testing import CliRunner

from pland_cli.cli import main
from pland_cli.find import Entry, build_entries, format_line, normalize, search


def _top(words: list[str], n: int) -> list[Entry]:
    return search(build_entries(main), words)[:n]


def test_find_lohndaten():
    top = [(e.method, e.path) for e in _top(["lohndaten"], 3)]
    assert ("get", "/users/{id}/contractVersions") in top


def test_find_rechnung_stornieren():
    top = [(e.method, e.path) for e in _top(["rechnung", "stornieren"], 5)]
    assert ("post", "/invoices/setToCanceled") in top


def test_find_german_plural():
    assert ("customers", "list") in [(e.group, e.command) for e in _top(["kunden"], 5)]


def test_find_german_verb():
    top = [(e.group, e.command) for e in _top(["rechnung", "versenden"], 5)]
    assert ("invoice", "send") in top


def test_find_compound_keeps_its_key():
    # storno itself must count, not only its synonym cancel (cancel commands live in many groups)
    assert _top(["stornorechnung"], 1)[0].group == "invoice-storno"


def test_find_kundenportal_finds_client():
    # its own key wins over the shorter prefix key kunde -> customer
    assert "client" in {e.group for e in _top(["kundenportal"], 3)}


def test_find_urlaub_finds_absences():
    assert "absences" in {e.group for e in _top(["urlaub"], 15)}


def test_normalize_umlauts():
    assert normalize("Übertrag") == ["uebertrag"]
    assert normalize("contractVersions/{id}") == ["contract", "versions", "id"]


def test_search_weights_and_ties():
    entries = [
        Entry("b", "other", "Cancel an invoice", "post", "/b", "confirm", "legacy"),
        Entry("a", "other", "Cancel an invoice", "post", "/a", "confirm", "legacy"),
        Entry("c", "cancel", "Something", "post", "/c", "confirm", "legacy"),
        Entry("d", "other", "Something", "post", "/d/canceled", "confirm", "legacy"),
        Entry("e", "other", "Nothing", "get", "/e", "free", "legacy"),
    ]
    # name 3 > summary 2 > path 1 (prefix match), equal scores by group, no match left out
    assert [e.group for e in search(entries, ["cancel"])] == ["c", "a", "b", "d"]


def test_find_no_match():
    result = CliRunner().invoke(main, ["find", "qqxzzv"])
    assert result.exit_code == 0
    assert json.loads(result.stdout) == []
    assert "pland --help" in result.stderr


def test_find_includes_enriched():
    result = CliRunner().invoke(main, ["find", "active", "users", "--fields", "group,command,source"])
    assert result.exit_code == 0
    assert {"group": "users", "command": "active", "source": "enriched"} in json.loads(result.stdout)


def test_find_output_shape():
    hits = json.loads(CliRunner().invoke(main, ["find", "lohndaten"]).stdout)
    assert hits and set(hits[0]) == {"group", "command", "summary", "method", "path", "risk", "source"}
    entry = Entry("users", "get", "Get a user", "get", "/users/{id}", "free", "legacy")
    assert format_line(entry) == "pland users get — Get a user [free] (legacy)"
