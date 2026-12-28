# Contributing

Issues and PRs welcome. This is an **inofficial, community** client for the
pland.app API — not affiliated with pland.app.

## Before opening a PR

Run the same checks CI runs (Python 3.11+, [uv](https://docs.astral.sh/uv/)):

```sh
uv sync --extra dev
uv run pytest -q -m "not live"
uv run ruff check src tests
uv run mypy src/pland_cli/core src/pland_cli/utils src/pland_cli/enrichment src/pland_cli/_codegen
```

A PR that fails any of them will not merge.

## Generated vs. hand-written code

`src/pland_cli/commands/` is **auto-generated** — do not edit it by hand.
`load_spec()` (`src/pland_cli/_codegen/spec.py`) builds the spec from four
layers, in this order, and tags every operation with `x-pland-source`:

1. **`openapi.legacy.yaml`** — the `openapi.yaml` pland published until 2026-11,
   frozen. Never edited (source `legacy`).
2. **`openapi.yaml`** — a verbatim copy of `https://docs.pland.app/openapi.yaml`
   (source `documented`). Per operation it replaces the legacy one, but query
   parameters only legacy knows are kept: the server still applies them.
3. **`openapi.discovered.yaml`** — routes the pland dashboard calls that neither
   spec documents, each confirmed live on its `x-pland-verified` date (source
   `discovered`). It only adds operations; one the first two layers already
   have is an error.
4. **`openapi.overlay.yaml`** — corrections, applied last: `remove` drops
   operations the API no longer serves, `params` fixes misnamed or
   misdocumented query parameters, `paths` adds or corrects operations,
   `required_params` records which query parameters the server requires, and
   `schemas` corrects `components/schemas`.

All four files ship in the wheel. To pick up an upstream change, regenerate:

```sh
curl -sL https://docs.pland.app/openapi.yaml -o openapi.yaml
uv run python -m pland_cli._codegen.generate   # rebuilds commands/
uv run python -m pland_cli._codegen.skillgen   # rebuilds skills/references/commands.md
uv run pytest -q -m "not live"
```

Every overlay entry must be verified against cloud-api.pland.app before it
lands, and `test_overlay_is_a_pure_correction_layer` fails once upstream fixes
a point — that's the signal to delete the entry. A command that existed in
0.7.2 may only disappear when the overlay's `remove` drops its operation
(`tests/test_command_names_stable.py`).

### Refreshing the dashboard routes and dead operations

`scripts/discover/` talks to the live API with GET and the non-existent method
`PROBE` only (which never runs a handler) and never prints or stores a response
body. Its [README](./scripts/discover/README.md) has the details.

- `uv run python -I scripts/discover/probe.py dead` lists every operation of
  `load_spec()` the router no longer serves — candidates for the overlay's
  `remove`.
- `uv run python -I scripts/discover/probe.py required > required_params.yaml`
  asks every pure read which query parameters it requires; its output replaces
  the overlay's `required_params` section.
- `node scripts/discover/extract.mjs "$TOOLS"` (with acorn installed into a temp
  dir, see the README) parses the dashboard bundles without executing them,
  then `uv run python -I scripts/discover/build_candidates.py` drops the routes
  the spec already has and probes the rest. Review `scripts/discover/out/candidates.yaml`
  by hand before anything moves into `openapi.discovered.yaml`; `out/` is
  gitignored and never committed.

New writes touching payroll, vacation balances, number ranges, signatures,
company-wide settings or pland's own billing must classify as 🔴
(`src/pland_cli/_codegen/security.py`); `tests/test_security_conformance.py`
pins the risk distribution, so change its numbers deliberately.

Behaviour that can't be expressed in the spec (broken server-side filters,
client-side pagination, convenience flows) lives in `src/pland_cli/enrichment/`
as hand-maintained **enriched commands**, registered via the `@enrich` registry.
That's the right place for new logic.

## Trying commands by hand

`pland` talks to the live account by default. An empty `PLAND_API_KEY` does not prevent
that: the CLI then takes the key from `~/.config/pland/config.toml`. Force a manual run
offline:

```sh
PLAND_CONFIG=/nonexistent PLAND_BASE_URL=http://127.0.0.1:9 uv run pland <group> <command>
```

Go live only for a planned check, with GET or `PROBE`, and never print a response body: it
holds employee and customer data. Tell a coding agent the same before it runs the CLI.

## Releasing

Raise `__version__` in `src/pland_cli/__init__.py`, move the `[Unreleased]` entries of
CHANGELOG.md under the new version, merge, then push an annotated tag `vX.Y.Z`.
`.github/workflows/release.yml` builds the package and creates the GitHub release.

## No private data

Never commit real API keys, customer names, salaries, object IDs, or any
pland.app account data — not in code, tests, fixtures, or commit messages. Test
fixtures under `tests/fixtures/` are written by hand (`"***"` names, synthetic
IDs); never record one from a live account. See [SECURITY.md](./SECURITY.md).

## Commit style

Short, imperative subject line. Reference the issue in the body, not the subject.
Keep the working tree green (`pytest`/`ruff`/`mypy`) on every commit.
