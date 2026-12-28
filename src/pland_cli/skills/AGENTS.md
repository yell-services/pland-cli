# pland-cli — Anleitung für Agenten

Agent-native CLI für die pland.app API. Befehl: `pland` (1,030 commands in 89 groups).

## Installation & Key
```bash
uv tool install git+https://github.com/yell-services/pland-cli
pland auth set-key     # führt der User selbst aus, in seinem eigenen Terminal
pland auth status      # zeigt "has_key", nie den Key
```
Never ask for the key in the chat and never write it into a command: it would stay in the
transcript and opens the whole account.

## Bedienung
- Find → describe → call, never guess a name:
  `pland find <words>` (German domain words work: `pland find urlaubskonto`) →
  `pland describe <group> <command>` (parameters with formats, body, risk, source, a
  runnable `example`) → call. Also `pland <group> --help`, `pland schema <Name>`.
- Output is JSON whenever stdout is not a terminal, errors included; `--json` still works.
- Global options go anywhere: `--json`, `--profile`, `--fields`. Exception: `repl` takes them before it (`pland --profile beta repl`).
- `--fields _id,general.name` keeps only those fields (dotted = nested; per item on a list).
- Responses hold personal data (names, wages, sick leave): fetch only the fields you need, and
  put them into a file, issue, commit or another service only when the user asked for that.
- Options take both spellings (`--user-id` = `--userId`). Dates: epoch ms, `YYYY-MM-DD` or
  ISO (naive = Europe/Berlin); a bare date on an upper bound (`--to`, `--end`, …) ends that
  day. Sort: `--sort -issuedOn`, `--sort issuedOn:asc`. Required inputs are checked before
  the request.
- Group aliases resolve: `objects`, `salaries`, `timetracking`, `invoices`, `tours`, `employees`.
- Listen: `--all` für vollständige Pagination.
- Writes (POST/PATCH/PUT/DELETE): preview with `--dry-run`, show the user the preview, run
  it only after their OK (one exception: a POST that only calculates or renders, see
  Schutzlayer). That includes risk `free`: such a write runs at once and nothing asks
  (`pay-types create-salary`, `logbuch send-chat-message`, deleting a draft invoice). A dry
  run sends nothing and returns `{"dry_run": true, "method", "url", "path", "params", "body"}` —
  verify `url` matches the profile you meant. Reads have no `--dry-run`; a few still act, so
  ask first: `templates download --send-copy-to-email`, `banking sync-fin-api-transactions`,
  `banking start-background-update`, `settings announce-*-einvoice-recheck`.
- Profile: `--profile prod|beta|local` (Default `prod`).

## Source tiers
`find`/`describe` show `source`, `--help` a `Source:` line: `documented` (pland's current
docs), `legacy` (documented by pland until 2026-11, still served), `discovered`
(undocumented, route confirmed live on the `verified` date, mostly from the pland
dashboard — its writes were never executed live: dry-run first, check the body against
`describe`, ask the user before the first real call, never send a real write to learn a
field name), `enriched` (hand-written, prefer it).

New in 0.8.0: payroll data versions (`users get-past-contract-versions`), vacation account
(`users get-leave-account`), number ranges (`company list-number-ranges`), e-invoice,
forms and signatures, tours (`tours list`), Paula assistant and automations, banking, team
chat, e-mail. Use `pland find` for the rest.

## Schreibende Operationen — Schutzlayer

Commands sind nach Risiko markiert: 🟡 (confirm) und 🔴 (critical) im `--help`.

- **Niemals** eigenmächtig `--yes` setzen, um eine 🟡-Bestätigung zu umgehen — frage
  zuerst den User ausdrücklich um Zustimmung in dieser Sitzung.
- 🔴-Operationen (Lohnzeilen und Freigaben in `salary`, Mitarbeiter löschen, Massen-
  löschung, Account-Änderung, Rechnungen stornieren) lassen sich **nicht** mit `--yes`
  freigeben. Sie verlangen ein getipptes Bestätigungswort — am Terminal, oder per
  `--confirm <TOKEN>` für einen Aufrufer ohne TTY. **Setze `--confirm` niemals
  eigenmächtig** — es ersetzt das Tippen, nicht die Zustimmung, und die musst du
  vorher ausdrücklich einholen. Im Zweifel den User selbst bestätigen lassen.
- Also 🔴 since 0.8.0: payroll data versions, vacation account, entitlements and leave
  notices (sending one is 🟡), number ranges, signatures, company-wide settings, e-invoice
  configurations, invoice corrections, pland's own billing, seats and support area,
  payroll export configs, Paula agents, demo data, the customer's public token links
  (`/client/forms`, `/client/sign`, offer accept/decline). Many bulk variants sit one tier
  above the single-item command, but `update-many` of `users`, `customers`, `contacts`,
  `equipment` and `assignments` is only 🟡. Not 🔴 although they change pay: `pay-types`,
  `surcharges`, `users update`. GETs can be gated too: `banking delete-all-integrations`,
  `client accept-offer` and `client decline-offer` are 🔴.
- A free write accepts `--yes` and ignores it; that is no reason to pass it.
- Vor jedem Schreiben erst `--dry-run` zeigen, dann fragen. Ohne Rückfrage läuft nur ein
  freier POST, der rechnet, filtert oder ein PDF erzeugt: `calculate-*`, `*-preview`, `*-pdf`,
  `jobs check-user-capacity`, `salary get-overview-for-*`, `users filter`. Nie bei Source
  `discovered` (zeigt `pland find`): diese Schreibbefehle wurden noch nie ausgeführt.
- **Viele Schreibvorgänge:** `pland batch run --file ops.json` bündelt sie hinter
  **einer** Rückfrage (Stufe = höchstes Risiko in der Datei; nur freie Schreibvorgänge:
  gar keine Rückfrage). Erst `--dry-run`
  zeigen, dann den User die Datei freigeben lassen. As JSON it returns
  `{dry_run, count, risk, confirmToken, operations}`; read `operations` to check
  every request the file would send. 🔴 verlangt auch im Batch das Token
  (Terminal oder `--confirm`, siehe oben). Query-Parameter lassen sich
  in einem Batch-Eintrag nicht abbilden — u. a. `jobs delete` (`splitDate`, `type`,
  `teamId`) niemals batchen, sondern einzeln ausführen.
- A batch stops at its first failure (exit 1, report on stdout with `succeeded`,
  `failures`, `notRun`, `hint`): nothing after the failed entry is sent. Never run the same
  file again, since the entries before the failure are done. Look up the current state,
  write a new file with what is missing, and ask again with its own `--dry-run`.
  `mayHaveGoneThrough: true` is not a refusal: look that record up before you send it again.

## Wichtige Fallstricke
- Zeitstempel sind Unix-Millisekunden. Date options convert `YYYY-MM-DD`; `--data` needs ms.
- `from`/`to`-Serverfilter unzuverlässig → enriched Commands filtern clientseitig:
  - `pland salary for-object --object-id <id> --from YYYY-MM-DD --to YYYY-MM-DD`
  - `pland time-tracking in-range --from <d> --to <d> [--unapproved]`
  - `pland absences in-range --from <d> --to <d> [--approved-only]`
- `objectId` bei Invoices ignoriert → `pland invoice drafts --object-id <id>`.
- Dokumente: `pland documents upload <pdf> --kind faktura|regular`.
- A send command reaches the real customer: without `sendToEmail` the mail goes to the stored
  address, `send-letters` sends paid post. Name the address before you ask. `skipped` in the
  response means nothing was sent.
- `jobs patch` wraps job fields in `"job"`; `userIds` replaces the assigned users (leaving
  it out unassigns all). Inside `job`, `targetTime` (seconds) and `iCalendar` are required,
  and `iCalendar` replaces the series' recurrence: read the job first (`pland jobs view
  <ID>`) and send its current `iCalendar` and user back unless they are meant to change.
- Leave routes answer 409 while the leave ledger is off; Paula routes 403 while the
  assistant is off.
- Removed in 0.8.0: `complaints` and 21 other commands (routes no longer served).

## Fehlerformat
Errors go to stderr as `{"ok": false, "error": {"status", "title", "detail"}}`, exit ≠ 0.
API errors (exit 1): pland's `title` is always "There was an error :/", the cause is in
`detail`. Config, usage and guard errors: `"status": null`, the message in `title`,
`detail` empty or a hint (exit 3 for a missing API key, 1 for a batch file the CLI refuses,
else 2). `describe`/`schema` with an unknown name: `"status": 404`, exit 2.

Vollständige Referenz: `references/commands.md` (generiert) — grep it, never load it whole.
Workflows: `references/workflows.md`. Details: `references/gotchas.md`.
