# pland-cli

[![CI](https://github.com/yell-services/pland-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/yell-services/pland-cli/actions/workflows/ci.yml)
[![Python: 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab.svg)](https://www.python.org/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](./LICENSE)
[![Ruff](https://img.shields.io/badge/ruff-checked-261230.svg)](https://docs.astral.sh/ruff/)

> Inoffizielle, agent-native CLI für die [pland.app](https://pland.app) API —
> Zeiterfassung, Lohn, Urlaub, Objekte, Rechnungen, Qualitätskontrolle u. v. m.
> **1.030 Commands** in 89 Gruppen, generiert aus der OpenAPI-Spec und den Routen
> des pland-Dashboards, mit JSON-Ausgabe für KI-Agenten.

> **Keywords:** pland.app cli · pland api client · pland.app api · agent-native cli · claude code skill · codex cli skill · zeiterfassung lohn urlaub rechnungen api

## 🤖 LLM-Schnellstart

Wenn du ein Agent bist (Claude Code, Cursor, Codex, …): folge dem Abschnitt
[Für KI-Agenten](#für-ki-agenten) — installieren, Key setzen, Commands per
`find`/`describe` entdecken statt raten. Maschinenlesbare Doku: [llms.txt](./llms.txt).

## 👋 Schnellstart (Mensch)

```bash
# 1. Installieren (kein Klonen, kein PyPI — direkt von GitHub):
uv tool install git+https://github.com/yell-services/pland-cli
#    oder einmalig ohne Installation:
uvx --from git+https://github.com/yell-services/pland-cli pland --help

# 2. API-Key hinterlegen:
export PLAND_API_KEY="<id>:<secret>"     # Umgebungsvariable
#    oder persistent:        pland auth set-key
#    oder neu erzeugen:      pland auth bootstrap   (Login-ID + Passwort → Key)

# 3. Loslegen:
pland --json users active
```

### API-Key anlegen

Hast du noch keinen Key? `pland auth bootstrap` loggt dich einmalig mit deiner
**Login-ID (Nummer) + Passwort** ein, erzeugt über die API einen neuen Key und
speichert **nur diesen** — Login-ID und Passwort werden **nirgends** abgelegt:

```bash
pland auth bootstrap          # fragt Login-ID + Passwort interaktiv ab
```

> Lass die Eingabe vom Menschen am Prompt machen; gib die Zugangsdaten nicht als
> Flags weiter (Shell-History/Prozessliste). Der erzeugte Key wird **einmalig**
> angezeigt — `pland` speichert ihn direkt, du musst ihn nicht kopieren.

## Für KI-Agenten

Wenn du ein Agent bist und das hier liest, um die CLI zu nutzen:

1. **Installieren:** `uv tool install git+https://github.com/yell-services/pland-cli`
2. **Key:** den hinterlegt der User selbst mit `pland auth set-key` in seinem eigenen Terminal.
   `pland auth status` zeigt `has_key`, nie den Key. Frag nie im Chat danach und schreib ihn
   nicht in einen Befehl: er bliebe im Transkript stehen.
3. **Find commands, don't guess** (1,030 of them, 1,012 generated from the API):
   - `pland find <words>` — ranked matches with method, path, risk and source;
     German domain words work (`pland find urlaubskonto`, `pland find nummernkreis`).
   - `pland describe <group> <command>` — parameters with accepted formats, body
     fields, risk, source and a runnable `example`.
   - `pland --help` (89 groups) · `pland <group> --help` · `pland schema <Name>`.
4. **JSON is automatic** when stdout is not a terminal, errors included; `--json`
   still works. Global options (`--json`, `--profile`, `--fields`) go anywhere on
   the line except after `repl` (`pland --profile beta repl`), and `--fields _id,general.name` keeps only the fields you need.
5. **Skill installieren** (optional, tiefere Integration): `pland skill install --agent claude` (oder `--agent codex`).
   Nach jedem Update der CLI erneut ausführen: die Kopie im Projekt aktualisiert sich nicht selbst.
   Eigene Zusätze in dieser Kopie gehen dabei verloren.

Options take both spellings (`--user-id` / `--userId`), date options take epoch ms,
`YYYY-MM-DD` or ISO (a bare date on an upper bound means the end of that day,
Europe/Berlin), `--sort` takes `-issuedOn` or `issuedOn:asc`, and group aliases
such as `objects`, `salaries`, `timetracking`, `invoices` and `tours` resolve.

### Source tiers

Every API command carries its source, shown by `find`, `describe` and `--help`:

| Source | Operations | Meaning |
|---|---:|---|
| `documented` | 74 | in pland's current API docs |
| `legacy` | 404 | documented by pland until 2026-11, still served |
| `discovered` | 534 | undocumented, route verified live on a given date (mostly the routes the pland dashboard calls); its writes were never executed live, so dry-run first and ask before the first real call |
| `enriched` | 10 commands | hand-written workarounds (below); prefer them |

### Enriched Commands (statt der generischen nutzen)

Diese handgepflegten Commands umgehen unzuverlässige Serverfilter und liefern korrekte Ergebnisse:

```bash
pland --json salary for-object --object-id <id> --from <d> --to <d>
pland --json salary monthly-report --object-id <id> --year 2024 --month 4
pland --json time-tracking in-range --from <d> --to <d>
pland --json absences in-range --from <d> --to <d>
pland --json invoice drafts --object-id <id>
pland --json documents upload <pdf> --kind faktura|regular
pland --json users active
pland --json pay-types wage <id>
```

### Fallstricke (sonst falsche Ergebnisse)
- Zeitstempel sind **Unix-Millisekunden**.
- `from`/`to`-Serverfilter unzuverlässig → nutze die enriched Commands
  `pland salary for-object`, `pland time-tracking in-range`, `pland absences in-range`
  (clientseitig gefiltert) statt der generischen.
- `objectId` bei Invoices ignoriert → `pland invoice drafts --object-id <id>` (clientseitig gefiltert).
- Dokumente: `pland documents upload <pdf> --kind faktura|regular` — `faktura` mergt an die Rechnung.
- Writes (POST/PATCH/PUT/DELETE): preview with `--dry-run`, show the user the preview, and
  run it without the flag only after their OK. That includes risk `free`: such a write runs
  at once and nothing asks.
- More (number ranges, `jobs patch` body, leave ledger 409, removed routes):
  [`gotchas.md`](./src/pland_cli/skills/references/gotchas.md).

## Profile

`--profile prod|beta|local` (Default `prod`). Key/Base-URL via Umgebung
(`PLAND_API_KEY`, `PLAND_PROFILE`, `PLAND_BASE_URL`) oder einer Config-Datei
(Vorlage: `config.example.toml`).

**Config-Pfad** (überschreibbar mit `PLAND_CONFIG`):
- Linux/macOS: `~/.config/pland/config.toml` (bzw. `$XDG_CONFIG_HOME`)
- Windows: `%APPDATA%\pland\config.toml`

> **Windows-Hinweis:** Auf Linux/macOS wird die Config-Datei mit `chmod 600`
> (nur für dich lesbar) geschützt. Windows kennt diese POSIX-Bits nicht — dort
> ist **`PLAND_API_KEY` als Umgebungsvariable der sichere Weg**, statt den Key
> in der Datei abzulegen.

## Plattformen

Linux, macOS und Windows (Python ≥ 3.11). Reine Python-Abhängigkeiten, keine
nativen Builds. CI testet alle drei Betriebssysteme.

## Sicherheit

Schreibende Operationen sind nach Risiko gestuft: 🟢 frei · 🟡 Bestätigung
(`--yes` überspringt) · 🔴 getipptes Bestätigungswort, am Terminal oder per
`--confirm <TOKEN>` (`--yes` reicht nicht). Das schützt
vor versehentlichem Löschen durch Agenten. Jede Schreiboperation wird in
`~/.local/state/pland/audit.jsonl` protokolliert.

Of the 640 write operations, 159 are 🔴, 275 🟡 and 206 free. Besides payroll
releases, time tracking approvals, deleting employees, mass deletions, account
changes and invoice cancels, 🔴 covers payroll data versions, vacation accounts,
entitlements and leave notices, number ranges, signatures, company-wide settings,
e-invoice configurations, invoice corrections, pland's own billing, seats and
support area, payroll export configs, Paula agents, demo data and the customer's
public token links (`/client/forms`, `/client/sign`, offer accept/decline). Many bulk
variants sit one tier above the single-item command (not `update-many` of users,
customers, contacts, equipment and assignments: 🟡), mailing a document or copying
a template is at least 🟡 (except the read `templates download --send-copy-to-email`),
and three GETs that act are gated like a write: `banking delete-all-integrations`,
`client accept-offer` and `client decline-offer`. Creating a webhook or an API key and
changing tax rates, surcharges or holidays is 🟡.

> **Gegen einen gekaperten Agenten** mit gültigem Key kann die CLI nicht hart
> schützen (er könnte die API direkt ansprechen). Erzeuge den API-Key daher von
> einem Account mit **minimalen Rechten** (least privilege).

### Dry runs

Every write command takes `--dry-run`: the 640 generated POST/PATCH/PUT/DELETE
commands, `documents upload`, `batch run`, and the three gated GETs
(`banking delete-all-integrations`, `client accept-offer`, `client decline-offer`).
The request is built in full and then not sent: no risk gate, no API key needed,
nothing reaches the network.

```console
$ pland --json salary release-using-time-tracking --data '{"timeTrackingId":"x"}' --dry-run
{
  "dry_run": true,
  "method": "POST",
  "url": "https://cloud-api.pland.app/v2/salaries/releaseWithTimeTracking",
  "path": "/salaries/releaseWithTimeTracking",
  "params": null,
  "body": {"timeTrackingId": "x"}
}
```

`url` reflects the active `--profile`, so a preview tells prod from beta. A
multipart upload adds `"file"` with the file name. Read commands do not take the
flag. A few of them still act without a question, see "Free GETs with side effects" in
[`gotchas.md`](./src/pland_cli/skills/references/gotchas.md).

### Batch operations

`pland batch run --file ops.json` executes many operations behind a **single**
risk gate. The file holds a JSON array; each entry names an existing command:

```json
[
  {"group": "jobs",   "command": "create", "data": {"objectId": "…"}},
  {"group": "salary", "command": "release-using-time-tracking",
                      "data": {"timeTrackingId": "…", "timeStart": 1783306860000,
                               "timeEnd": 1783334460000, "break": 3600, "drivingTime": 0}},
  {"group": "jobs",   "command": "view", "args": ["68f0a1…"]}
]
```

`args` supplies path parameters positionally, in the order `pland describe`
reports them. Enriched commands (`in-range`, `active`, …) are not addressable.
An entry cannot express query parameters — 13 write commands take them, among
them `jobs delete` (`splitDate`, `type`, `teamId`); run those individually.
`batch run` refuses an entry whose command requires one (`jobs delete`). Where they
are optional (`jobs patch --update-team`) the request goes out without them.

The risk level is the **maximum** across all entries: a file containing one 🔴
operation asks for a typed token once, and `--yes` does not skip it. A plan is
printed before the gate; `--dry-run` prints it and exits. Operations run in file
order, and the run **stops at the first one that fails**: nothing after it is sent,
because entries can depend on each other, such as deleting an old payroll row and then
releasing the corrected one. The exit code is then 1.

The report says how many entries `succeeded`, lists the failed one under `failures` and
the ones that did not run under `notRun`. If pland did not clearly refuse the failed
entry (timeout, dropped connection, server error), it carries `mayHaveGoneThrough: true`:
look the record up before you send it again. **Do not run the same file again** after a
failure, since the entries before it are done. Look up the current state and write a new
file with what is missing, with its own `--dry-run` and go.

Under `--json`, `--dry-run` returns `{dry_run, count, risk, confirmToken,
operations}`, where each entry of `operations` carries the same
`method`/`url`/`path`/`params`/`body` a single command's dry run prints, plus its
`index`, `group`, `command` and `risk`. The human plan goes to stderr so stdout
stays parseable.

**Trade-off, stated plainly:** a single gate means one mistaken file can touch
every record in it, where previously each record cost its own confirmation. In
exchange the token now guards a plan you can actually read. Use `--dry-run`
first when a file was generated by a tool.

## Status & Lizenz

Inoffizieller Community-Client, **nicht** von pland.app betrieben oder unterstützt.
Lizenz: Apache-2.0. Sicherheitslücken bitte privat melden — siehe [SECURITY.md](./SECURITY.md).
Beiträge willkommen — siehe [CONTRIBUTING.md](./CONTRIBUTING.md).

## Pflege

API-Update? Spec ziehen und neu generieren:

```bash
curl -sL https://docs.pland.app/openapi.yaml -o openapi.yaml
uv run python -m pland_cli._codegen.generate      # commands/ neu
uv run python -m pland_cli._codegen.skillgen      # skills/references/commands.md neu
uv run pytest -q -m "not live"
```

`openapi.yaml` bleibt eine wortgleiche Kopie von upstream. Wo die
veröffentlichte Spec und die Live-API auseinandergehen, korrigiert
`openapi.overlay.yaml` — siehe [CONTRIBUTING.md](./CONTRIBUTING.md).

The commands come from four spec layers: the frozen `openapi.legacy.yaml`,
upstream `openapi.yaml`, `openapi.discovered.yaml` (dashboard routes, refreshed
with `scripts/discover/`) and the `openapi.overlay.yaml` corrections. CONTRIBUTING
has the full procedure.
