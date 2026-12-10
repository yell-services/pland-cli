from pland_cli._codegen.skillgen import build_commands_reference

SPEC = {"paths": {
    "/absences/": {
        "get": {"tags": ["Absences"], "operationId": "listAbsences", "summary": "List absences"},
        "post": {"tags": ["Absences"], "operationId": "createAbsence", "summary": "Create absence",
                 "x-pland-source": "discovered", "x-pland-verified": "2026-12-10"},
    },
}}


def test_reference_groups_commands_by_group():
    md = build_commands_reference(SPEC)
    assert "## absences\n\nAbsences (Abwesenheiten):" in md
    assert "`pland absences list`" in md
    assert "List absences" in md
    assert "`pland absences create`" in md


def test_reference_has_source_column():
    md = build_commands_reference(SPEC)
    assert "| Command | Methode | Source | Beschreibung |" in md
    assert "| `pland absences list` | GET | legacy | List absences |" in md
    assert "| `pland absences create` | POST | discovered | Create absence |" in md
