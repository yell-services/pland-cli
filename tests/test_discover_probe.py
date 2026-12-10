import importlib.util
from pathlib import Path

import httpx
import pytest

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


def test_parse_allowed_stops_at_a_following_message():
    assert probe.parse_allowed(
        "Method not allowed. Must be one of: GET, PATCH; Failed to parse Id: x") == {"GET", "PATCH"}


def test_parse_missing():
    assert probe.parse_missing("Missing parameters. Required parameters are: from, to") == ["from", "to"]
    assert probe.parse_missing(
        "Missing parameters. Required parameters are: fieldKey; Other thing") == ["fieldKey"]
    assert probe.parse_missing("Not found.") is None
    assert probe.parse_missing("") is None


def test_parse_missing_is_the_runtime_parser():
    from pland_cli._codegen.runtime import missing_params

    assert probe.parse_missing is missing_params


# --- decision logic against a fake server ------------------------------------

def _client(handler):
    return httpx.Client(base_url="https://api.test/v2", transport=httpx.MockTransport(handler))


def _err(status, message):
    return httpx.Response(status, json={"errors": [{"message": message}]})


def test_probe_methods_retries_429_then_reads_the_answer(monkeypatch):
    monkeypatch.setattr(probe.time, "sleep", lambda s: None)
    answers = iter([httpx.Response(429), _err(405, "Method not allowed. Must be one of: GET")])
    seen = []

    def handler(request):
        seen.append(request.method)
        return next(answers)

    assert probe.probe_methods(_client(handler), "/a/") == {"GET"}
    assert seen == ["PROBE", "PROBE"]


@pytest.mark.parametrize("status", [401, 403, 500])
def test_probe_methods_refuses_to_read_auth_or_server_failures(status):
    with pytest.raises(RuntimeError, match=f"HTTP {status}"):
        probe.probe_methods(_client(lambda r: httpx.Response(status)), "/a/")


def test_dead_lists_unserved_methods_and_missing_routes(monkeypatch):
    spec = {"paths": {
        "/a/": {"get": {}, "post": {}, "parameters": []},
        "/b/{id}": {"get": {}},
        "/gone/": {"get": {}},
    }}
    monkeypatch.setattr(probe, "load_spec", lambda: spec)
    answers = {
        "/v2/a/": _err(405, "Method not allowed. Must be one of: GET"),
        f"/v2/b/{probe.DUMMY_ID}": _err(400, "Failed to parse Id: x"),
        "/v2/gone/": _err(404, "Not found."),
    }
    seen = []

    def handler(request):
        seen.append(request.method)
        return answers[request.url.path]

    assert probe.dead(_client(handler)) == [("POST", "/a/"), ("GET", "/gone/")]
    # one PROBE per URL, nothing else
    assert seen == ["PROBE", "PROBE", "PROBE"]


def _q(name, required=False):
    return {"name": name, "in": "query", "required": required, "schema": {"type": "string"}}


_REQUIRED_SPEC = {"paths": {
    # answers "Missing": `to` becomes required, `from` already is (no entry)
    "/a/": {"get": {"operationId": "listA", "tags": ["A"],
                    "parameters": [_q("from", True), _q("limit")]}},
    # answers 200: the spec's required `q` is not
    "/b/{id}": {"get": {"operationId": "getB", "tags": ["B"],
                        "parameters": [{"name": "id", "in": "path"}, _q("q", True)]}},
    # dummy id rejected: unknown, nothing emitted
    "/c/{id}": {"get": {"operationId": "getC", "tags": ["C"],
                        "parameters": [{"name": "id", "in": "path"}, _q("q", True)]}},
    # an action in the path, and a gated GET: skipped, never sent
    "/d/syncAll": {"get": {"operationId": "getSync", "tags": ["D"]}},
    "/integrations/banking/deleteAllBankingIntegrations": {
        "get": {"operationId": "deleteAllBankingIntegrations", "tags": ["Banking"]}},
    # writes are not probed and not listed
    "/e/": {"post": {"operationId": "createE", "tags": ["E"]}},
}}


def test_required_reads_missing_and_success_answers():
    answers = {
        "/v2/a/": _err(400, "Missing parameters. Required parameters are: from, to"),
        f"/v2/b/{probe.DUMMY_ID}": httpx.Response(200, json={"secret": "never read"}),
        f"/v2/c/{probe.DUMMY_ID}": _err(400, "Failed to parse Id: x"),
    }
    seen = []

    def handler(request):
        seen.append(f"{request.method} {request.url.path}?{request.url.query.decode()}")
        return answers[request.url.path]

    result = probe.required(_client(handler), _REQUIRED_SPEC, delay=0)

    assert result["required_params"] == {"/a/": {"get": {"to": True}},
                                         "/b/{id}": {"get": {"q": False}}}
    assert result["skipped"] == ["GET /d/syncAll",
                                 "GET /integrations/banking/deleteAllBankingIntegrations"]
    assert result["probed"] == 3
    assert result["unknown"] == ["GET /c/{id}: 400 Failed to parse Id: x"]
    assert result["stopped"] is None
    assert seen == ["GET /v2/a/?", f"GET /v2/b/{probe.DUMMY_ID}?", f"GET /v2/c/{probe.DUMMY_ID}?"]


def test_required_stops_cleanly_on_a_persistent_429(monkeypatch):
    monkeypatch.setattr(probe.time, "sleep", lambda s: None)

    def handler(request):
        if request.url.path == "/v2/a/":
            return _err(400, "Missing parameters. Required parameters are: to")
        return httpx.Response(429)

    result = probe.required(_client(handler), _REQUIRED_SPEC, delay=0)

    assert result["required_params"] == {"/a/": {"get": {"to": True}}}
    assert result["stopped"] == "GET /b/{id}: HTTP 429"
