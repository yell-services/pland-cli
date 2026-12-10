"""openapi.discovered.yaml: the routes the pland dashboard uses beyond the spec."""
import re
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

import yaml

from pland_cli._codegen.security import classify
from pland_cli._codegen.spec import load_spec

_ROOT = Path(__file__).resolve().parents[1]
_MUST_HAVE = Path(__file__).parent / "fixtures" / "discovered_must_have.tsv"
_METHODS = ("get", "post", "put", "patch", "delete")
_PLACEHOLDER = re.compile(r"\{[^}]+\}")

# Group exceptions to the first-segment rule, by path prefix. Banking sits under
# /integrations, whose legacy routes are webhooks; filed there, no agent looks
# for bank connections.
_TAG_EXCEPTIONS = {"/integrations/banking/": "Banking"}

# Design 2026-12-10 §6.4: a new write under these touches payroll, vacation
# balances, number ranges, signatures, company-wide settings, pland's own
# billing or a customer's token link, so it is critical. Found with the routes:
# Paula seats are licences pland bills, export configs shape the payroll export,
# a Paula agent carries its billing type, and /support is pland's staff area.
_CRITICAL = re.compile(
    r"/(settings|company|leaveNotices|absences/holidayClaim|invoices/eInvoiceConfigs"
    r"|payTypeTemplates/apply|salaries/lockMany|salaries/assignTimeTracking"
    r"|surcharges/updatePayTypes|billing|pland-products|subscription|upsell|support"
    r"|client/forms|client/sign|assistant/seats|export-configs)(/|$)"
    r"|/paula/agents/[^/]+$"
    r"|/users/[^/]+/(contractVersions|leave)"
    r"|/forms/[^/]+/signature/"
    r"|/invoices/[^/]+/corrections"
    r"|/integrations/banking/(connections/[^/]+$|.*delete)"
    r"|/absences/([^/]+/)?recalculatePaidTime",
    re.IGNORECASE,
)

# §6.4 "🟡 at least": sending, Paula automations that act on their own,
# template archive/copy.
_CONFIRM_FLOOR = re.compile(
    r".*/(send[^/]*|resend|email|compose|reply)$"
    r"|/task-automations(/|$)|/paula/workflows"
    r"|.*/templates/.*/(archive|copy|duplicate)$",
    re.IGNORECASE,
)


# Read once per module: the merged spec takes seconds to load.
@cache
def _spec():
    return load_spec()


@cache
def _discovered():
    raw = yaml.safe_load((_ROOT / "openapi.discovered.yaml").read_text(encoding="utf-8"))
    return [(method, path, op) for path, ops in raw["paths"].items()
            for method, op in ops.items() if method in _METHODS]


def _x_keys(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if str(key).startswith("x-"):
                yield key
            yield from _x_keys(value)
    elif isinstance(node, list):
        for item in node:
            yield from _x_keys(item)


def test_discovered_ops_have_required_keys():
    ops = _discovered()
    assert ops
    for method, path, op in ops:
        where = f"{method.upper()} {path}"
        missing = {"operationId", "tags", "summary", "description", "x-pland-verified"} - set(op)
        assert not missing, f"{where}: missing {sorted(missing)}"
        assert len(op["tags"]) == 1, where
        # Public repo: probe answers and dashboard strings stay in the local candidates.
        assert set(_x_keys(op)) == {"x-pland-verified"}, where
        # merge_layers drops the discovered file's components, so a $ref would dangle.
        assert "$ref" not in str(op), where


def test_operation_ids_unique_across_layers():
    ids = Counter(op.get("operationId") for ops in _spec()["paths"].values()
                  for method, op in ops.items() if method in _METHODS)
    assert not [op["operationId"] for _, _, op in _discovered() if ids[op["operationId"]] != 1]


def test_must_have_routes_present():
    discovered = {(method.upper(), _PLACEHOLDER.sub("{}", path))
                  for method, path, _ in _discovered()}
    missing = []
    for line in _MUST_HAVE.read_text(encoding="utf-8").splitlines():
        method, path = line.split("\t")
        if (method, _PLACEHOLDER.sub("{}", path)) not in discovered:
            missing.append(line)
    assert not missing


def test_tag_follows_first_path_segment():
    tags: dict[str, Counter] = defaultdict(Counter)
    for path, ops in _spec()["paths"].items():
        for method, op in ops.items():
            if method in _METHODS and op.get("x-pland-source") in ("legacy", "documented"):
                tags[path.strip("/").split("/")[0]][(op.get("tags") or ["Untagged"])[0]] += 1

    wrong = []
    for method, path, op in _discovered():
        expected = next((tag for prefix, tag in _TAG_EXCEPTIONS.items()
                         if path.startswith(prefix)), None)
        segment = path.strip("/").split("/")[0]
        if expected is None and segment in tags:
            expected = tags[segment].most_common(1)[0][0]
        if expected is not None and op["tags"] != [expected]:
            wrong.append(f"{method.upper()} {path}: {op['tags']} (want {expected})")
    assert not wrong


def test_leave_ledger_noted():
    for method, path, op in _discovered():
        if re.match(r"/users/\{[^}]+\}/leave|/leaveNotices", path):
            assert "leave ledger" in " ".join(op["description"].split()), path


def test_anti_goal_writes_are_critical():
    wrong = []
    for method, path, op in _discovered():
        if method == "get":
            continue
        risk = classify(method, path, op["tags"][0])
        last = path.rstrip("/").split("/")[-1]
        if not _CRITICAL.match(path):
            continue
        # §6.4's own exceptions: previews change nothing (pland's staff routes
        # stay gated all the same), sending a leave notice is a send like any other.
        if last.lower().endswith("preview") and not path.startswith("/support/"):
            expected = "free"
        elif path.startswith("/leaveNotices/") and last == "send":
            expected = "confirm"
        else:
            expected = "critical"
        if risk != expected:
            wrong.append(f"{method.upper()} {path}: {risk} (want {expected})")
    assert not wrong


def test_confirm_floor_holds():
    free = [f"{method.upper()} {path}" for method, path, op in _discovered()
            if method != "get" and _CONFIRM_FLOOR.match(path)
            and classify(method, path, op["tags"][0]) == "free"]
    assert not free
