import pytest
import yaml

from pland_cli._codegen.extract import extract_operations
from pland_cli._codegen.spec import LOADER, apply_overlay, load_spec, merge_layers


def _q(name):
    return {"name": name, "in": "query", "schema": {"type": "string"}}


def _spec(paths=None, schemas=None):
    return {"paths": paths or {}, "components": {"schemas": schemas or {}}}


def test_upstream_replaces_operation_but_keeps_legacy_only_query_params():
    legacy = _spec({"/a/": {"get": {"summary": "old", "parameters": [_q("limit"), _q("userIds")]}}})
    upstream = _spec({"/a/": {"get": {"summary": "new", "parameters": [_q("limit")]}}})

    op = merge_layers(legacy, upstream, _spec())["paths"]["/a/"]["get"]

    assert op["summary"] == "new"
    assert [p["name"] for p in op["parameters"]] == ["limit", "userIds"]
    assert op["x-pland-source"] == "documented"


def test_legacy_only_operation_is_tagged_legacy():
    legacy = _spec({"/a/": {"get": {"summary": "a"}}, "/b/": {"post": {"summary": "b"}}})
    upstream = _spec({"/a/": {"get": {"summary": "a"}}})

    paths = merge_layers(legacy, upstream, _spec())["paths"]

    assert paths["/b/"]["post"]["x-pland-source"] == "legacy"
    assert paths["/a/"]["get"]["x-pland-source"] == "documented"


def test_discovered_adds_and_is_tagged_discovered():
    discovered = _spec({"/a/": {"post": {"summary": "d", "x-pland-verified": "2026-12-10"}}})

    paths = merge_layers(_spec({"/a/": {"get": {}}}), _spec(), discovered)["paths"]

    assert set(paths["/a/"]) == {"get", "post"}
    assert paths["/a/"]["post"]["x-pland-source"] == "discovered"
    assert paths["/a/"]["post"]["x-pland-verified"] == "2026-12-10"


def test_discovered_duplicate_raises():
    with pytest.raises(ValueError, match="GET /a/"):
        merge_layers(_spec({"/a/": {"get": {}}}), _spec(), _spec({"/a/": {"get": {}}}))


def test_upstream_schema_wins_by_name():
    legacy = _spec(schemas={"Job": {"title": "old"}, "Gone": {"title": "legacy"}})
    upstream = _spec(schemas={"Job": {"title": "new"}})

    schemas = merge_layers(legacy, upstream, _spec())["components"]["schemas"]

    assert schemas == {"Job": {"title": "new"}, "Gone": {"title": "legacy"}}


def test_overlay_keeps_source_of_corrected_op_and_tags_added_ops_discovered():
    spec = _spec({"/a/": {"post": {"summary": "wrong", "x-pland-source": "documented"}}})
    overlay = {
        "verified": "2026-08-09",
        "paths": {
            "/a/": {"post": {"summary": "fixed"}},
            "/b/": {"get": {"summary": "added"}},
            "/c/": {"get": {"summary": "added later", "x-pland-verified": "2026-09-30"}},
        },
    }

    paths = apply_overlay(spec, overlay)["paths"]

    assert paths["/a/"]["post"] == {"summary": "fixed", "x-pland-source": "documented"}
    assert paths["/b/"]["get"]["x-pland-source"] == "discovered"
    assert paths["/b/"]["get"]["x-pland-verified"] == "2026-08-09"
    assert paths["/c/"]["get"]["x-pland-verified"] == "2026-09-30"


def test_overlay_entry_may_carry_its_own_source_and_skips_non_methods():
    spec = _spec({"/a/": {"post": {"summary": "wrong", "x-pland-source": "documented"}}})
    overlay = {"verified": "2026-08-09", "paths": {
        "/a/": {"post": {"summary": "fixed", "x-pland-source": "legacy"}},
        "/b/": {"get": {"summary": "added", "x-pland-source": "legacy"}, "parameters": []},
    }}

    paths = apply_overlay(spec, overlay)["paths"]

    assert paths["/a/"]["post"]["x-pland-source"] == "legacy"
    assert paths["/b/"]["get"]["x-pland-source"] == "legacy"
    assert "parameters" not in paths["/b/"]


def test_operation_carries_source_and_verified_as_text():
    import datetime

    spec = _spec({"/a/": {"get": {"tags": ["A"], "operationId": "listA",
                                  "x-pland-source": "discovered",
                                  "x-pland-verified": datetime.date(2026, 12, 10)}},
                  "/b/": {"get": {"tags": ["A"], "operationId": "listB"}}})

    by_path = {op.path: op for op in extract_operations(spec)}

    assert (by_path["/a/"].source, by_path["/a/"].verified) == ("discovered", "2026-12-10")
    assert (by_path["/b/"].source, by_path["/b/"].verified) == ("legacy", None)


def test_real_spec_tags_every_operation():
    spec = load_spec()
    paths = spec["paths"]
    untagged = [f"{m.upper()} {p}" for p, ops in paths.items() for m, op in ops.items()
                if "x-pland-source" not in op]
    assert untagged == []
    assert paths["/documents/tags"]["get"]["x-pland-source"] == "documented"
    assert paths["/offers/"]["get"]["x-pland-source"] == "legacy"
    # Overlay: an added route is discovered and dated, a correction keeps its source.
    by_key = {(op.method, op.path): op for op in extract_operations(spec)}
    users_self = by_key[("get", "/users/self")]
    assert (users_self.source, users_self.verified) == ("discovered", "2026-08-09")
    assert by_key[("post", "/offers/send")].source == "legacy"
    # legacy definitions with a path fix (trailing slash) keep their tier
    assert by_key[("get", "/invoiceReminders/templates/")].source == "legacy"
    assert by_key[("post", "/invoiceReminders/templates/")].source == "legacy"


def test_spec_parses_with_libyaml_when_available():
    assert LOADER is (yaml.CSafeLoader if yaml.__with_libyaml__ else yaml.SafeLoader)
