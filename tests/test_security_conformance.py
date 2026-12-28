from pland_cli._codegen import security
from pland_cli._codegen.extract import extract_operations
from pland_cli._codegen.security import classify, risk_of
from pland_cli._codegen.spec import load_spec

_WRITE = {"post", "put", "patch", "delete"}

def _write_ops():
    spec = load_spec()
    for path, methods in (spec.get("paths") or {}).items():
        for method, op in (methods or {}).items():
            if method in _WRITE and isinstance(op, dict):
                tag = (op.get("tags") or ["Untagged"])[0]
                yield method, path, tag

def test_every_write_op_has_valid_level():
    for method, path, tag in _write_ops():
        level = classify(method, path, tag)
        assert level in {"free", "confirm", "critical"}, (method, path, tag, level)

def test_distribution_matches_spec():
    from collections import Counter
    c = Counter(classify(m, p, t) for m, p, t in _write_ops())
    # Verteilung (verifiziert gegen die aktuelle Spec). Bei Spec-Updates bewusst anpassen.
    # 29 -> 30 / 168 -> 167: setToCanceled is critical again (see security.py).
    # 0.8.0: the overlay drops 24 writes the API no longer serves (5 critical,
    # 5 free, 14 confirm) and moves the reminder-template create to its
    # trailing-slash path, where rule 14 makes it free like every create on a
    # resource root (30 -> 25 / 167 -> 163 / 122 -> 107).
    # 0.8.0: discovered routes add 345 writes (128 critical, 53 free, 164 confirm)
    # (25 -> 153 / 163 -> 216 / 107 -> 271). Then the 🟡 floor (a PDF mailed, a
    # template duplicated: free -> confirm) and three bulk variants one tier above
    # their single item (confirm -> critical): 153 -> 156 / 216 -> 214 / 271 -> 270.
    # Two more bulk variants (article defaults, automation setup): 156 -> 158 / 270 -> 268.
    # Demo data writes sample records into the real company: 158 -> 159 / 268 -> 267.
    assert c["critical"] == 159, c
    # Tax rates, surcharges, holidays (update, delete), webhook and API key create: 214 -> 206.
    assert c["free"] == 206, c
    # 123 -> 122: the overlay drops PATCH /company, a 🟡 the API cannot serve.
    assert c["confirm"] == 275, c
    # 0.8.0: four spec layers added two GETs, so only the 24 dropped writes count.
    # 0.8.0: discovered routes (295 -> 640).
    assert sum(c.values()) == 640, c


def test_gated_gets_are_exactly_these():
    """A GET is free unless a path segment names an action (risk_of); a new one must be seen."""
    gated = sorted(
        f"{op.group} {op.command} {risk_of(op.method, op.path, op.tag)}"
        for op in extract_operations(load_spec())
        if op.method == "get" and risk_of(op.method, op.path, op.tag) != "free"
    )
    assert gated == [
        "banking delete-all-integrations critical",
        "client accept-offer critical",
        "client decline-offer critical",
    ]


def test_confirm_floor_lowers_nothing_critical(monkeypatch):
    """The floor returns early: it must not hide a rule further down that says critical."""
    ops = list(_write_ops())
    floored = {op: classify(*op) for op in ops}
    monkeypatch.setattr(security, "_confirm_floor", lambda bare, last: False)
    unfloored = {op: classify(*op) for op in ops}
    changed = [op for op in ops if floored[op] != unfloored[op]]
    assert changed, "the floor applies to no write: the test checks nothing"
    assert not [op for op in changed if unfloored[op] == "critical"]
