---
name: pland
description: "Use when interacting with the pland.app API — employees/HR, time tracking (Zeiterfassung), payroll/salaries (Lohn) and payroll data versions, absences, vacation account and leave ledger (Urlaub), jobs and tours, customer objects, invoices (Rechnungen), offers, credits, number ranges, e-invoice (XRechnung/ZUGFeRD), forms and signatures, quality control, documents, banking, team chat, e-mail, Paula assistant and automations. Provides the `pland` CLI (1,030 commands in 89 groups, searchable with `pland find`) with JSON output for agents."
---

# pland-cli

Agent-native CLI für die pland.app API (deutsche HR-/ERP-/Facility-Plattform).

## Setup (einmalig)

```bash
# Installieren — direkt von GitHub, kein PyPI nötig:
uv tool install git+https://github.com/yell-services/pland-cli
# oder ohne Installation ausführen:
uvx --from git+https://github.com/yell-services/pland-cli pland --help

# API-Key: den hinterlegt der User selbst, in seinem eigenen Terminal (oder als PLAND_API_KEY):
pland auth set-key                          # speichert in ~/.config/pland
pland auth status                           # zeigt "has_key", nie den Key
```

Never ask for the key in the chat and never write it into a command: it would stay in the
transcript and opens the whole account. If `has_key` is false, ask the user to run
`pland auth set-key`.

## Grundregeln für Agenten

- **Find → describe → call. Never guess a name** — 1,030 commands, named after API paths:
  1. `pland find <words>` → ranked matches with method, path, risk and source. German
     domain words work: `pland find urlaubskonto`, `pland find nummernkreis`.
  2. `pland describe <group> <command>` → parameters with accepted formats, body fields,
     risk, source and a runnable `example`.
  3. Call it. `pland <group> --help` lists a group; `pland schema <Name>` prints a schema
     (e.g. `pland schema Absence`).
- **Output is JSON whenever stdout is not a terminal** (pipes, agent shells), errors
  included. `--json` still works and forces JSON on a terminal.
- **Global options go anywhere:** `--json`, `--profile`, `--fields` before or after the command. Exception: `repl` takes them before it (`pland --profile beta repl`).
- **`--fields _id,general.name`** keeps only those fields (dotted = nested; on a list, per
  item). Use it to keep big responses small. Dry-run previews and errors are never cut.
- **Responses hold personal data** (names, addresses, wages, sick leave). Fetch only the
  fields the task needs with `--fields`, and put them into a file, issue, commit or another
  service only when the user asked for that.
- **Options:** both spellings work (`--user-id` = `--userId`). Date options take epoch ms,
  `YYYY-MM-DD` or ISO (naive = Europe/Berlin); a bare date on an upper bound (`--to`,
  `--end`, `--dt-end-to`, …) means the end of that day. Sort: `--sort -issuedOn` or
  `--sort issuedOn:asc`. Missing required options and arguments fail before any request.
- **Group aliases:** API path names and obvious words resolve (`objects`, `salaries`,
  `timetracking`, `invoices`, `tours`, `employees`); `--help` lists only the real names.
- **Listen:** Default eine Seite; `--all` paginiert vollständig (mit Dedup).
- **Writes (POST/PATCH/PUT/DELETE):** preview with `--dry-run`, show the user the preview,
  and run it without the flag only after their OK (one exception: a POST that only calculates
  or renders, see Schutzlayer). That includes risk `free`: such a write
  runs at once and nothing asks. Some of them matter:
  - `pay-types create-salary`, `time-tracking add-manually`, `logbuch send-chat-message`
  - `delete` on `invoice`, `offers`, `credit` and `invoice-storno` is marked 🟡, but a draft
    is deleted without a question
- **Dry run:** nothing is sent and no key is needed; you get back
  `{"dry_run": true, "method", "url", "path", "params", "body"}` (plus `"file"` for
  an upload). Check `url` against the profile you meant. Read commands have no
  `--dry-run`. A few of them still act, with no question, so ask first:
  `templates download --send-copy-to-email` (sends mail), `banking sync-fin-api-transactions`,
  `banking start-background-update`, `settings announce-*-einvoice-recheck`.
- **Profile:** `--profile prod|beta|local` (Default `prod`).

## Source tiers — how far to trust a command

`find` and `describe` show `source`; a generated command's `--help` has a `Source:` line.

- `documented` — in pland's current API docs.
- `legacy` — documented by pland until 2026-11, still served.
- `discovered` — undocumented, verified live: the route was confirmed on the `verified`
  date (most come from the routes the pland dashboard calls, a few GETs from probing), but
  names, descriptions and bodies are inferred. **Discovered writes were never executed
  live:** always `--dry-run` first, check the body against `describe`, and ask the user
  before the first real call. Never send a real write to learn a field name from the 400.
- `enriched` — hand-written (`(enriched)` in `--help`), works around unreliable server
  behaviour. Prefer it over the generic command.

## Areas added in 0.8.0 (a read to start from)

| Area | Example |
|---|---|
| Payroll data versions | `pland users get-past-contract-versions <USER_ID>` |
| Vacation account / leave ledger | `pland users get-leave-account <USER_ID> --as-of 2026-12-31` |
| Number ranges | `pland company list-number-ranges` |
| E-invoice | `pland invoice get-missing-einvoice-values <INVOICE_ID>` |
| Forms and signatures | `pland forms list-templates` |
| Tours (`wrappers` in the API) | `pland tours list` |
| Paula assistant and automations | `pland task-automations list` |
| Banking, team chat, e-mail | `pland banking list-bank-connections`, `pland team-chats list-people`, `pland emails list` |

Many writes here are 🔴 (see below); `find`, `describe` and `--help` show each one's risk.
Anything not listed: `pland find <words>`.

## Schreibende Operationen — Schutzlayer

Commands sind nach Risiko markiert: 🟡 (confirm) und 🔴 (critical) im `--help`.

- **Niemals** eigenmächtig `--yes` setzen, um eine 🟡-Bestätigung zu umgehen — frage
  zuerst den User ausdrücklich um Zustimmung in dieser Sitzung.
- 🔴-Operationen (Lohnzeilen und Freigaben in `salary`, Mitarbeiter löschen, Massen-
  löschung, Account-Änderung, Rechnungen stornieren) lassen sich **nicht** mit
  `--yes` freigeben. Sie
  verlangen ein getipptes Bestätigungswort — am Terminal, oder per
  `--confirm <TOKEN>` für einen Aufrufer ohne TTY. Das Token muss stimmen, sonst
  bricht der Aufruf ab. **Setze `--confirm` niemals
  eigenmächtig** — es ersetzt das Tippen, nicht die Zustimmung, und die musst du
  vorher ausdrücklich einholen. Im Zweifel den User selbst bestätigen lassen.
  Solche Läufe stehen als `*_confirmed_flag` im Audit-Log, getrennt von den
  wirklich getippten.
- **Changes pay, but is not 🔴:** `pay-types`, `surcharges`, `users update|update-many`,
  `absences update`. Read the tier with `describe` before you rely on it.
- **Also 🔴 since 0.8.0:** payroll data versions, vacation account, entitlements and leave
  notices (sending one is 🟡), number ranges, signatures, company-wide settings (new writes
  under `/settings` and `/company`), e-invoice configurations, invoice corrections, pland's
  own billing, seats and support area, payroll export configs, Paula agents, demo data
  (`demo activate-data`) and the customer's public token links (`/client/forms`,
  `/client/sign`, offer accept/decline). Many bulk variants sit one tier above the
  single-item command (`absences approve` 🟡, `absences approve-many` 🔴), but `update-many` of
  `users`, `customers`, `contacts`, `equipment` and `assignments` is only 🟡, whatever the
  number of records. A GET can be gated too:
  `banking delete-all-integrations` deletes every bank connection, `client accept-offer` /
  `client decline-offer` act for the customer; all three are 🔴.
- A free write accepts `--yes` and ignores it; that is no reason to pass it.
- Vor jedem Schreiben erst `--dry-run` zeigen, dann fragen. Ohne Rückfrage läuft nur ein
  freier POST, der rechnet, filtert oder ein PDF erzeugt: `calculate-*`, `*-preview`, `*-pdf`,
  `jobs check-user-capacity`, `salary get-overview-for-*`, `users filter`. Nie bei Source
  `discovered` (zeigt `pland find`): diese Schreibbefehle wurden noch nie ausgeführt.
- **Viele Schreibvorgänge:** `pland batch run --file ops.json` bündelt sie hinter
  **einer** Rückfrage (Stufe = höchstes Risiko in der Datei; nur freie Schreibvorgänge:
  gar keine Rückfrage). Erst `--dry-run`
  zeigen, dann den User die Datei freigeben lassen. As JSON (piped or `--json`) the dry
  run returns `{dry_run, count, risk, confirmToken, operations}` — read `operations`
  to check every request the file would send. 🔴 verlangt auch im Batch das getippte
  Token (Terminal oder `--confirm`, siehe oben) — der Dry-Run nennt es unter
  `confirmToken`. Query-Parameter lassen sich
  in einem Batch-Eintrag nicht abbilden — u. a. `jobs delete` (`splitDate`, `type`,
  `teamId`) niemals batchen, sondern einzeln ausführen.
- **A batch stops at its first failure** (exit 1, report on stdout): nothing after the
  failed entry is sent. The report has `succeeded`, `failures`, `notRun` and a `hint`.
  Never run the same file again, since the entries before the failure are done and a
  repeated release can pay twice. Look up the current state, write a new file with what is
  missing, and ask again with its own `--dry-run`. `mayHaveGoneThrough: true` (timeout,
  dropped connection, server error) is not a refusal: look that record up before you send
  it again.

## Fallstricke (sonst falsche Ergebnisse) — Details: references/gotchas.md

- **Timestamps sind Unix-Millisekunden** (`from`, `to`, `dtStart`, `dtEnd`, `trackingJobDate`).
  Date options convert `YYYY-MM-DD` for you; values inside `--data` must be ms.
- **`from`/`to`-Serverfilter sind unzuverlässig** bei Salaries/Absences/Time Tracking → nutze
  die enriched Commands, die clientseitig filtern, statt der generischen:
  - `pland salary for-object --object-id <id> --from YYYY-MM-DD --to YYYY-MM-DD`
  - `pland time-tracking in-range --from <d> --to <d> [--unapproved]`
  - `pland absences in-range --from <d> --to <d> [--approved-only]`
- **`objectId` wird bei Invoices ignoriert** → `pland invoice drafts --object-id <id>` filtert clientseitig.
- **Dokumente:** `pland documents upload <pdf> --kind faktura|regular` — `faktura` mergt an die Rechnung.
- **A send command reaches the real customer.** Without `sendToEmail`
  an offer, credit, storno or assignment confirmation goes to the address stored on the
  document or customer, and `send-letters` sends paid post. Tell the user which address it
  will be before you ask for their OK. The response does not show who got the mail, and
  `skipped` means nothing was sent (gotchas.md, "Sending any faktura document").
- **`jobs patch`** wraps the job fields in `"job"`: `{"job": {…}, "userIds": […]}`, and
  `userIds` replaces the assigned users: leaving it out unassigns all of them. Inside
  `job`, `targetTime` (seconds) and `iCalendar` are required, and `iCalendar` replaces
  the recurrence of the series: read the job first (`pland jobs view <ID>`) and send its
  current `iCalendar` and user back unchanged unless they are meant to change (example
  in gotchas.md).
- **Leave routes** (`/users/{id}/leave*`, `/leaveNotices*`) answer 409 while the company's
  leave ledger is off; Paula routes answer 403 while the assistant is off. Neither is a bug.
- **Removed in 0.8.0:** the `complaints` group and 21 other commands whose routes pland no
  longer serves (list in the CHANGELOG). `PATCH /timetracking/{id}` does not exist.

## Häufige Workflows — references/workflows.md

- Monatsstunden eines Objekts (nur Zeiten, die schon in den Lohn freigegeben sind; offene
  zeigt `time-tracking in-range --unapproved`): `pland --json salary monthly-report --object-id <id> --year 2024 --month 4`
- Abgerechnete Zeiteinträge im Zeitraum: `pland --json salary for-object --object-id <id> --from 2024-04-01 --to 2024-04-30`
- Aktive Mitarbeiter: `pland --json users active`
- Entwurfs-Rechnungen: `pland --json invoice drafts --object-id <id>`
- Stundenlohn einer Lohnart: `pland --json pay-types wage <PAY_TYPE_ID>`

## Vollständige Command-Liste

`references/commands.md` (generated: every API command with method, source and summary,
1,000+ rows) is for searching, not reading: `grep -i leave references/commands.md`. Never
load it whole; `pland find` is usually the faster way.

## Fehlerformat

Errors go to stderr as `{"ok": false, "error": {"status", "title", "detail"}}`, exit ≠ 0,
in JSON whenever stdout is not a terminal.

- **API errors** (exit 1) carry the HTTP status and pland's body under `raw`. pland's
  `title` is always "There was an error :/" — the cause is in `detail` (pland's
  `errors[].message`).
- **Config, usage and guard errors** (no API key, unknown option, missing argument, a
  refused confirmation) have `"status": null` and the message in `title`; `detail` is
  empty or a hint. Exit 3 for a missing API key, 1 for a batch file the CLI refuses
  (nothing was sent), else 2.
- **`describe` / `schema` with an unknown name:** `"status": 404`, exit 2.
