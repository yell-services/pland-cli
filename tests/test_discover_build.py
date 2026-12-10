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


def test_is_action_looks_at_sub_path_and_frontend_method():
    assert build.is_action("/payments/syncSumUp", "getX")
    assert build.is_action("/company/cache", "bustCompanyCache")
    assert not build.is_action("/payTypes/lastNumber", "getHighestNumberAvailable")


def test_probe_route_decisions():
    def handler(request):
        allowed = {"/users/000000000000000000000000/x": "GET", "/a": "GET"}
        if request.method == "GET":
            return httpx.Response(404, json={"errors": [{"message": "Not found."}]})
        if request.url.path == "/guarded":
            return httpx.Response(403, json={})
        if request.url.path in allowed:
            msg = f"Method not allowed. Must be one of: {allowed[request.url.path]}"
            return httpx.Response(400, json={"errors": [{"message": msg}]})
        return httpx.Response(400, json={"errors": [{"message": "Not found."}]})

    client = httpx.Client(base_url="https://api.test", transport=httpx.MockTransport(handler))
    # A handler's "Not found." for the dummy id; PROBE shows the route serves GET.
    assert build.probe_route(client, "GET", "/users/{id}/x")["live"] is True
    assert build.probe_route(client, "POST", "/a")["live"] is False
    assert build.probe_route(client, "POST", "/missing") == {
        "live": False, "verified": True, "status": "PROBE", "message": "Not found."}
    guarded = build.probe_route(client, "POST", "/guarded")
    assert guarded["live"] is True and guarded["verified"] is False
