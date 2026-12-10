import importlib.util
from pathlib import Path

import httpx

_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "discover" / "build_candidates.py"
_spec = importlib.util.spec_from_file_location("build_candidates", _SCRIPT)
assert _spec and _spec.loader
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)


def _route(method, path):
    return {"method": method, "path": path, "query": [], "body": [], "service": "s", "fn": "f",
            "context": []}


def test_normalize_ignores_placeholder_names():
    assert build.normalize("/users/{userId}/x") == build.normalize("/users/{id}/x")


def test_normalize_keeps_trailing_slash_distinct():
    assert build.normalize("/forms/") != build.normalize("/forms")


def test_subtract_drops_routes_known_to_the_spec():
    spec = {"paths": {"/users/{id}": {"get": {}, "parameters": []},
                      "/forms/": {"post": {}}}}
    routes = [_route("GET", "/users/{userId}"), _route("PATCH", "/users/{userId}"),
              _route("POST", "/forms/"), _route("POST", "/forms"), _route("GET", "/wrappers/")]
    left = [(r["method"], r["path"]) for r in build.subtract(routes, spec)]
    assert left == [("PATCH", "/users/{userId}"), ("POST", "/forms"), ("GET", "/wrappers/")]


_DUMMY = "0" * 24


def _client(answers, sent):
    """Mock API: ``answers[(method, path)] = (status, message)``; unknown -> "Not found."."""
    def handler(request):
        assert request.method in ("GET", "PROBE")  # never a write
        sent.append((request.method, request.url.path))
        status, message = answers.get((request.method, request.url.path), (400, "Not found."))
        body = {"errors": [{"message": message}]} if message else {}
        return httpx.Response(status, json=body)
    return httpx.Client(base_url="https://api.test", transport=httpx.MockTransport(handler))


def _allows(methods):
    return 400, f"Method not allowed. Must be one of: {methods}"


def test_sends_get_only_for_named_reads_without_action_segments():
    assert build.sends_get("/payTypes/lastNumber", "getHighestNumberAvailable")
    assert not build.sends_get("/payments/syncSumUp", "getX")
    assert not build.sends_get("/company/cache", "bustCompanyCache")
    assert not build.sends_get("/settings/eInvoiceRecheck/company/{id}", "announce")


def test_action_like_read_gets_probe_only():
    sent = []
    client = _client({("PROBE", "/company/cache"): _allows("GET")}, sent)
    for path, fn in [("/company/cache", "bustCompanyCache"),
                     ("/settings/eInvoiceRecheck/company/{id}", "announce")]:
        build.probe_route(client, "GET", path, fn)
    assert sent and all(method == "PROBE" for method, _ in sent)


def test_probe_route_decisions():
    sent = []
    client = _client({
        ("GET", f"/users/{_DUMMY}/x"): (404, "Not found."),
        ("PROBE", f"/users/{_DUMMY}/x"): _allows("GET"),
        ("PROBE", "/a"): _allows("GET"),
        ("PROBE", "/guarded"): (403, ""),
    }, sent)
    # A handler's "Not found." for the dummy id; PROBE shows the route serves GET.
    assert build.probe_route(client, "GET", "/users/{id}/x", "getX")["live"] is True
    assert build.probe_route(client, "POST", "/a")["live"] is False
    assert build.probe_route(client, "POST", "/missing") == {
        "live": False, "verified": True, "status": "PROBE", "message": "Not found."}
    guarded = build.probe_route(client, "POST", "/guarded")
    assert guarded["live"] is True and guarded["verified"] is False


def test_get_caught_by_an_id_route_is_dropped_without_probe_rescue():
    sent = []
    client = _client({("GET", "/salaries/exportDetails"): (400, "Failed to parse Id: exportDetails"),
                      ("PROBE", "/salaries/exportDetails"): _allows("GET, PATCH")}, sent)
    result = build.probe_route(client, "GET", "/salaries/exportDetails", "getExportDetails")
    assert result["live"] is False and result["message"].startswith("caught by")
    assert sent == [("GET", "/salaries/exportDetails")]


def test_get_without_a_usable_message_goes_through_probe():
    sent = []
    client = _client({("GET", "/a/empty"): (404, ""),
                      ("GET", "/a/postOnly"): _allows("POST")}, sent)
    assert build.probe_route(client, "GET", "/a/empty", "getEmpty")["live"] is False
    assert ("PROBE", "/a/empty") in sent
    assert build.probe_route(client, "GET", "/a/postOnly", "getPostOnly")["live"] is False


def test_probe_only_route_answering_like_its_id_sibling_is_unverified():
    sent = []
    client = _client({("PROBE", "/x/literal"): _allows("GET, PATCH"),
                      ("PROBE", f"/x/{_DUMMY}"): _allows("GET, PATCH"),
                      ("PROBE", "/x/own"): _allows("POST")}, sent)
    assert build.probe_route(client, "POST", "/x/literal")["live"] is False  # POST not served
    patch = build.probe_route(client, "PATCH", "/x/literal", "rename")
    assert patch["live"] is True and patch["verified"] is False
    own = build.probe_route(client, "POST", "/x/own", "create")
    assert own["live"] is True and own["verified"] is True


def test_unify_placeholders_gives_one_name_per_path():
    routes = [_route("GET", "/calls/{_callId}"), _route("PATCH", "/calls/{id}"),
              _route("PUT", "/ranges/{id}/active"), _route("GET", "/ranges/{key}/active")]
    assert [r["path"] for r in build.unify_placeholders(routes)] == [
        "/calls/{id}", "/calls/{id}", "/ranges/{key}/active", "/ranges/{key}/active"]
