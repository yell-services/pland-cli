from pland_cli._codegen.security import classify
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
    assert c["critical"] == 158, c
    assert c["free"] == 214, c
    # 123 -> 122: the overlay drops PATCH /company, a 🟡 the API cannot serve.
    assert c["confirm"] == 268, c
    # 0.8.0: four spec layers added two GETs, so only the 24 dropped writes count.
    # 0.8.0: discovered routes (295 -> 640).
    assert sum(c.values()) == 640, c
