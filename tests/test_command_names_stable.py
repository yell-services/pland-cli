from pathlib import Path

import yaml

from pland_cli._codegen.extract import extract_operations
from pland_cli._codegen.spec import load_spec

_ROOT = Path(__file__).resolve().parents[1]
_FIXTURE = Path(__file__).parent / "fixtures" / "commands_0_7_2.tsv"


def test_every_0_7_2_command_still_exists():
    """A 0.7.2 command may only vanish if the overlay removes its operation."""
    current = {(op.group, op.command) for op in extract_operations(load_spec())}
    overlay = yaml.safe_load((_ROOT / "openapi.overlay.yaml").read_text(encoding="utf-8"))
    removed = {(m, path) for path, methods in (overlay.get("remove") or {}).items()
               for m in methods}

    missing = []
    for line in _FIXTURE.read_text(encoding="utf-8").splitlines():
        group, command, method, path = line.split("\t")
        if (group, command) not in current and (method.lower(), path) not in removed:
            missing.append(f"{group} {command} ({method} {path})")
    assert not missing, "0.7.2 commands lost without an overlay remove: " + ", ".join(missing)
