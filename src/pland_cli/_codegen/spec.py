from __future__ import annotations

from importlib import resources
from pathlib import Path

import yaml

_METHODS = ("get", "post", "put", "patch", "delete")
# libyaml parses the spec layers ~5x faster than the pure-Python loader, same dicts
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _read(name: str) -> str | None:
    """Paket-Ressource lesen; im editable dev-tree Fallback auf das Repo-Root.

    The spec YAMLs are copied into the package only on a wheel build
    (``[tool.hatch.build.targets.wheel.force-include]``).
    """
    res = resources.files("pland_cli").joinpath(name)
    if res.is_file():
        return res.read_text(encoding="utf-8")
    root = Path(__file__).resolve().parents[3] / name
    return root.read_text(encoding="utf-8") if root.exists() else None


def apply_overlay(spec: dict, overlay: dict) -> dict:
    """Korrekturen aus openapi.overlay.yaml auf die Spec anwenden.

    Five sections: ``remove`` (operations the API does not serve), ``params``
    (misnamed or misdocumented query parameters), ``paths`` (endpoints the spec
    does not know about, or operations it describes wrongly),
    ``required_params`` (path → method → query parameter → required, from
    ``probe.py required``; a parameter the operation lacks is added) and
    ``schemas`` (corrections to ``components/schemas``, merged per top-level key
    so an entry fixing ``required`` leaves ``properties`` untouched). See the
    comments in that file.
    """
    paths = spec.setdefault("paths", {})

    for path, methods in (overlay.get("remove") or {}).items():
        ops = paths.get(path)
        if not ops:
            continue
        for method in methods:
            ops.pop(method, None)
        if not any(m in ops for m in _METHODS):
            del paths[path]

    fixes = overlay.get("params") or {}
    for op in (o for ops in paths.values() for o in ops.values() if isinstance(o, dict)):
        for param in op.get("parameters") or []:
            fix = fixes.get(param.get("name"))
            if fix:
                param.update(fix["set"])

    # A correction keeps the source of the operation it replaces; an operation
    # the overlay adds is a hand-verified undocumented route. An entry naming
    # its own x-pland-source overrides both.
    for path, ops in (overlay.get("paths") or {}).items():
        target = paths.setdefault(path, {})
        for method, op in ops.items():
            if method not in _METHODS:
                continue
            old = target.get(method)
            if old is None:
                op = {"x-pland-verified": overlay.get("verified"),
                      "x-pland-source": "discovered", **op}
            elif "x-pland-source" in old:
                op = {"x-pland-source": old["x-pland-source"], **op}
            target[method] = op

    for path, methods in (overlay.get("required_params") or {}).items():
        for method, names in methods.items():
            operation = (paths.get(path) or {}).get(method)
            if operation is None:
                continue
            # Copies throughout: lists and parameter objects may be shared with
            # another operation or with the overlay itself.
            params = operation["parameters"] = list(operation.get("parameters") or [])
            for name, required in names.items():
                i = next((i for i, p in enumerate(params)
                          if p.get("in") == "query" and p.get("name") == name), None)
                if i is None:
                    params.append({"name": name, "in": "query", "required": required,
                                   "schema": _schema_of(paths, name)})
                else:
                    params[i] = {**params[i], "required": required}

    schemas = spec.setdefault("components", {}).setdefault("schemas", {})
    for name, fields in (overlay.get("schemas") or {}).items():
        schemas.setdefault(name, {}).update(fields)

    return spec


def _schema_of(paths: dict, name: str) -> dict:
    """Schema of the first parameter called ``name`` anywhere in ``paths``, else a string."""
    for ops in paths.values():
        for op in ops.values():
            for p in (op.get("parameters") or []) if isinstance(op, dict) else []:
                if p.get("name") == name and "schema" in p:
                    return p["schema"]
    return {"type": "string"}


def merge_layers(legacy: dict, upstream: dict, discovered: dict) -> dict:
    """Merge the three spec inputs into ``legacy`` (mutated and returned).

    Upstream replaces a legacy operation, but query parameters only legacy knows
    are kept: pland dropped them from the docs, the server still applies them.
    Components: upstream wins per name. Discovered only adds operations; one the
    other two layers already have is an error. Every operation is tagged with
    ``x-pland-source``: ``legacy``, ``documented`` or ``discovered``.
    """
    paths = legacy.setdefault("paths", {})
    for ops in paths.values():
        for method, op in ops.items():
            if method in _METHODS:
                op["x-pland-source"] = "legacy"

    for path, ops in (upstream.get("paths") or {}).items():
        target = paths.setdefault(path, {})
        for method, op in ops.items():
            if method not in _METHODS:
                continue
            op = {**op, "x-pland-source": "documented"}
            known = {p.get("name") for p in op.get("parameters") or []}
            kept = [p for p in (target.get(method) or {}).get("parameters") or []
                    if p.get("in") == "query" and p.get("name") not in known]
            if kept:
                op["parameters"] = [*(op.get("parameters") or []), *kept]
            target[method] = op

    for path, ops in (discovered.get("paths") or {}).items():
        target = paths.setdefault(path, {})
        for method, op in ops.items():
            if method not in _METHODS:
                continue
            if method in target:
                raise ValueError(f"openapi.discovered.yaml: {method.upper()} {path} "
                                 "is already in the legacy or upstream spec")
            target[method] = {**op, "x-pland-source": "discovered"}

    components = legacy.setdefault("components", {})
    for kind, items in (upstream.get("components") or {}).items():
        components.setdefault(kind, {}).update(items)

    return legacy


def load_layers() -> dict:
    """legacy + upstream + discovered, merged: the spec before the overlay."""
    layers = []
    for name in ("openapi.legacy.yaml", "openapi.yaml", "openapi.discovered.yaml"):
        raw = _read(name)
        if raw is None:
            raise FileNotFoundError(
                f"{name} not found — neither as a package resource nor at the repo root."
            )
        layers.append(yaml.load(raw, Loader=LOADER))
    return merge_layers(*layers)


def load_spec(path: Path | None = None) -> dict:
    """The spec used for generation: the merged layers, overlay included.

    An explicitly passed ``path`` is loaded raw — for test fixtures and for
    comparing against a single untouched file.
    """
    if path is not None:
        return yaml.load(Path(path).read_text(encoding="utf-8"), Loader=LOADER)
    spec = load_layers()
    overlay = _read("openapi.overlay.yaml")
    return apply_overlay(spec, yaml.load(overlay, Loader=LOADER)) if overlay else spec
