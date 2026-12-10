import importlib.util
from pathlib import Path

_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "discover" / "probe.py"
_spec = importlib.util.spec_from_file_location("probe", _SCRIPT)
assert _spec and _spec.loader
probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(probe)


def test_parse_allowed_reads_method_list():
    assert probe.parse_allowed("Method not allowed. Must be one of: GET, PATCH") == {"GET", "PATCH"}


def test_parse_allowed_not_found_is_none():
    assert probe.parse_allowed("Not found.") is None


def test_parse_allowed_other_message_means_route_exists():
    assert probe.parse_allowed("Failed to parse Id: x") == set()


def test_fill_path_uses_enum_then_dummy_id():
    assert probe.fill_path("/upload/{type}", {"type": "articles"}) == "/upload/articles"
    assert probe.fill_path("/users/{id}", {}) == "/users/000000000000000000000000"
