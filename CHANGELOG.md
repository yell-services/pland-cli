# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.10.0] - 2026-12-28

### Changed

- **`pland batch run` stops at the first entry that fails.** It used to go on, so in a file
  with pairs that depend on each other, such as deleting an old payroll row and releasing the
  corrected one, a refused delete left the day paid twice. Nothing after the failed entry is
  sent now, whatever its tier; the exit code is still 1. The report names the entries that did
  not run (`notRun` in JSON) and what to do next (`hint`), and `failures[]` gains `path` and
  `mayHaveGoneThrough`: true after a timeout, a dropped connection or a server error, when
  pland may have carried the request out. Do not run the same file again after a failure: look
  up the current state and write a new file with what is missing.
- **Eight commands ask for confirmation (🟡) that were free:** `webhooks create`,
  `api-keys create-api-key`, and `update` and `delete` of `surcharges`, `tax-rates` and
  `holiday`. Scripts that call them need `--yes`, and so does a batch file that holds one of
  them and nothing 🔴. The 640 writes are now 159 🔴, 275 🟡 and 206 free.
- `absences in-range` returns every absence that overlaps the range. It used to leave out one
  that began before the first day, such as a sick leave running over the turn of the month, so
  expect more rows.
- The bundled skill asks for the user's OK before every write, also a free one, which runs at
  once; only a free POST that calculates or renders needs no question. It also tells an
  agent to leave the API key to the user, to name the recipient before it sends anything, to
  ask before a read that acts, and to keep personal data out of files and other services.
  An installed copy does not update itself: run `pland skill install` again.

### Fixed

- `invoice delete-einvoice-config` (🔴) asks for its confirmation word. It counted as a draft
  invoice and could run without.
- Free writes and `documents upload` are in the audit log, as the README says.
- `batch run` refuses a path argument `..` before the first request, and any unexpected error
  during a run ends in the report instead of a traceback.
- The help of `invoice-storno create-send` says that without `sendToEmail` the mail goes to
  the recipient stored on the storno.
- The skill and the README no longer promise more protection than the tiers give, and say that
  `salary monthly-report` counts only time already released into payroll.

### Removed

- `tests/record_fixtures.py`, which wrote live responses into the repository and left personal
  fields readable. Nothing used it.

## [0.9.0] - 2026-12-23

### Changed

- `pland repl` no longer takes `--json`, `--profile` or `--fields` after `repl`.
  The REPL runs every line with the options it started with, so
  `pland repl --profile beta` sent its commands to the default profile without a word. It now
  fails with exit 2; put the option first: `pland --profile beta repl`.
- Tested on Python 3.15.
- The lock file moves to the latest releases older than three days, among them click 8.5.1, click-repl
  0.4.1, httpx 0.29.0, PyYAML 6.0.4 and certifi 2026.11.20 (which has the fix for
  GHSA-6q48-6c7w-9gw2). The minimum versions in `pyproject.toml` are unchanged.

### Fixed

- `pland repl` runs commands again in the locked environment. With click-repl
  0.3.0 and Click 8.2 or later every line failed with `AttributeError: property
  'protected_args' of 'Context' object has no setter`; click-repl 0.4.1 works,
  and a test now runs a REPL line. If you see that error, upgrade click-repl.
- The bundled skill no longer says that a storno sent with `overrideEmail` reaches nobody:
  one with a stored recipient goes to the customer, as its section on the send routes says.

## [0.8.0] - 2026-12-10

### Added

- 518 routes the pland dashboard calls that neither published spec documents
  (`openapi.discovered.yaml`), each confirmed live on 2026-12-10 with a GET or the
  non-existent method `PROBE`, which never runs a handler. New areas: payroll data
  versions, vacation account and leave notices, number ranges, e-invoice
  configurations and the e-invoice upgrade, forms and signatures, tours and tour
  templates, Paula assistant, phone agents and automations, banking, team chats,
  e-mail accounts, and pland's own billing. The CLI now has 1,012 generated
  commands in 86 resource groups, up from 526 in 56.
- Four spec layers: the frozen `openapi.legacy.yaml` (what pland documented until
  2026-11), upstream `openapi.yaml`, `openapi.discovered.yaml` and the overlay.
  All four ship in the wheel.
- Source tiers. Every API command says where it comes from — `documented`,
  `legacy` ("documented by pland until 2026-11, still served") or `discovered`
  ("undocumented, verified live <date>") — in a `Source:` line of its `--help`
  and in `find` and `describe`. Discovered writes were never executed live.
- `pland find <words>` ranks commands by keyword, German domain words included
  (Lohn, Rechnung, Urlaub, Übertrag). No match prints an empty list, exit 0, with
  a hint on stderr.
- `--fields _id,general.name` keeps only the named fields of a response (dotted
  for nested, per item on a list). Dry-run previews, messages and errors are never
  projected; a projection that matches nothing names the top-level keys on stderr.
- Global options (`--json`, `--profile`, `--fields`) are accepted anywhere on the
  line, also after the subcommand.
- Options answer to both spellings, kebab-case and the API name (`--user-id` /
  `--userId`).
- Natural dates: epoch-ms options also take `YYYY-MM-DD` and ISO datetimes
  (naive = Europe/Berlin); a bare date on an upper bound (`to`, `end`, `until`)
  means 23:59:59.999 of that day, DST days included. Natural sort orders:
  `--sort -issuedOn`, `--sort issuedOn:asc`.
- Required options and arguments are checked before the request, including the
  query parameters the server requires but the spec does not mark
  (`required_params` in the overlay).
- Group aliases for the names agents guess, among them `objects`, `salaries`,
  `timetracking`, `invoices`, `tours`, `employees`, `stornos`; `--help` still
  lists only the real groups. Where only one of `get` / `get-by-id` exists, the
  other name reaches it.
- A one-line description for every group in `pland --help`.
- `describe` shows everything a call needs: query parameters with flags, type and
  accepted formats, body fields, response fields, risk, source, the verification
  date and a runnable `example`. It resolves group aliases.
- `--help` of a body command lists the body fields and points to the full schema.
- `jobs patch --update-team true` applies the update to all jobs of the team (a
  query parameter the spec documents).
- Free writes accept `--yes` and `--confirm` as hidden no-ops, so a cautious agent
  no longer fails on a write that needs no confirmation.
- `scripts/agent_usage_report.py`: aggregate statistics of how agents call the CLI,
  read from local Claude Code and Codex transcripts. It prints categories, never
  free text.
- `scripts/discover/`: extract the dashboard's routes without executing its
  bundles, subtract the known spec, and probe the rest live (`probe.py dead`
  finds operations the API no longer serves, `probe.py required` finds required
  query parameters).

### Changed

- Output is JSON whenever stdout is not a terminal, errors included; `--json`
  still works and forces JSON on a terminal. Config, usage and guard errors (no
  API key, unknown option, missing argument, refused confirmation) come out as
  `{"ok": false, "error": {"status": null, "title", "detail"}}` too.
- `batch run --dry-run` through a pipe now prints the JSON plan
  (`{dry_run, count, risk, confirmToken, operations}`) on stdout and the text
  plan on stderr; the "Run it with: --confirm <token>" line appears only on a
  terminal. Read the token from `confirmToken`.
- `describe` JSON shape: `query_params` and `path_params` are lists of objects
  instead of names, and `has_json_body` / `is_multipart` are gone. For enriched
  commands `help` is split into `summary` and `description`, and `options` are
  objects.
- Every write offers `--data`, also where the spec documents no body, and a
  DELETE sends a body when `--data` is given. `PlandClient.delete` takes an
  optional `json` argument. `batch run` sends a DELETE entry's `data` the same
  way, as its dry run shows; `data` on a GET entry is refused.
- 45 commands from 0.7.2 now refuse to run without the query parameters the spec
  marks required (exit 2, before any request), where 0.7.2 sent the request and
  let the server decide. Among them: `jobs delete` needs `--split-date` and
  `--type`, `search perform-global` needs `--search-term`, `jobs get-open`,
  `invoice export` and the salary overviews and exports need `--from` and `--to`,
  the `client` document and offer commands need `--zip-code`, and every
  `get-distinct-values` needs `--field-key`.
- Query options whose schema is a `$ref` to a boolean are typed as booleans
  (`users list --currently-working true`) instead of free text.
- `invoice-reminder-templates create` uses the trailing-slash path
  `/invoiceReminders/templates/` — without the slash the API falls into
  `/invoiceReminders/{id}` — and is free now (no `--yes` / `--confirm`), like the
  other template writes.
- `service-report generate-pdf` targets `POST /serviceReports/pdf`: no ID
  argument, a body with `fakturaDocumentIds`, a binary response (`--output`). It
  is free now; the old `/serviceReports/{id}/generatePDF` is no longer served.
- Enum filters stay free text, with the allowed values listed in `--help`; the
  server validates.
- The spec layers are parsed with libyaml where available, which makes `find`
  and `describe` more than twice as fast.

### Removed

Every command below lost its route: probed on 2026-12-10 with `PROBE`, the
router answered "Not found." or did not list the method. Their operations are in
the overlay's `remove`, and `scripts/discover/probe.py dead` reruns the check.

- `complaints` — the whole group: `assign`, `count`, `count-new`, `count-user`,
  `create`, `delete`, `get`, `get-distinct-values`, `get-generations-left`,
  `get-user`, `list`, `resolve`, `update`.
- `absences approve-multiple` (the dashboard approves several absences with
  `absences approve-many`, 🔴) and `absences update-full` (`PUT /absences/{id}`).
- `activity-types create-with-assignment`.
- `chat-legacy delete-channel`.
- `client create-user-unauthorized`, `client update-user-unauthorized`.
- `invoice create-payment-link`, `invoice create-stripe-account-link`.
- `material-orders finish`.
- `service-report create-preview`, `service-report duplicate`,
  `service-report generate-combined-pdf`, `service-report generate-zip`,
  `service-report get-or-create-chat`, `service-report set-multiple-to-faktured`.
- `time-tracking release-by-custom`, `time-tracking release-by-custom-by-admin`,
  `time-tracking release-by-target`, `time-tracking release-by-working`,
  `time-tracking sync-offline-batch`. `PATCH /timetracking/{id}` does not exist
  either; a time entry goes into payroll with `salary release-using-time-tracking`.
- `users set-end-date-for-and-all-jobs`.

### Fixed

- The enriched `absences in-range`, `time-tracking in-range`, `salary for-object`
  and `salary monthly-report` end `--to` at 23:59:59.999 local time on DST days
  too; they added a fixed 24 h before, one hour off on a 23 h or 25 h day.
- `pland --profile beta auth set-key` saves the key to `beta`; it wrote to `prod`
  unless `auth set-key` got its own `--profile`.

### Security

- New 🔴 areas: payroll data versions, vacation account, entitlements and leave
  notices (sending a notice is 🟡), number ranges, signatures, company-wide
  settings, e-invoice configurations, pland's own billing, seats, products,
  subscription and support area, payroll export configs and Paula agents. A route
  pland adds under one of these paths later is 🔴 without a new rule.
- Bulk variants sit one tier above their single-item command (e.g.
  `absences approve-many` 🔴 over `absences approve` 🟡, automation setup over a
  single automation).
- A GET whose path names a deletion, an acceptance or a decline is gated like a
  write: `banking delete-all-integrations` deletes every bank connection, and
  `client accept-offer` / `client decline-offer` (free in 0.7.2) accept or
  decline an offer on the customer's behalf. All three are 🔴.
- `demo activate-data` is 🔴: it writes sample records into the company's real
  data (invoices take real numbers, jobs reach payroll) and cannot be undone.
- Invoice corrections and the customer's public token links (`/client/forms`,
  `/client/sign`) are 🔴.
- A 🟡 floor for discovered sends and copies: mailing a document and duplicating
  a template ask first.
- Distribution of the 640 write operations: 159 🔴, 267 🟡, 214 free.

## [0.7.2] - 2026-09-30

### Fixed

- `invoice set-fixed` takes `fakturaDocumentIds`, not the published `ids` — the
  API says so in its 400. `fixedAtDate` keeps only the day: the API stores 00:00
  of it, whatever time was sent. The body is reachable as
  `pland schema SetInvoicesFixedRequest`.

## [0.7.1] - 2026-08-26

### Fixed

- The four faktura send routes take `sendToEmail` for the recipient, not the
  published `overrideEmail`. The API ignores the documented name — and does not
  fail on it: a document with no recipient of its own comes back under `skipped`
  with nothing sent, while a document that has one delivers **to the customer**.
  A recipient override that silently mails the customer is worse than none, and
  it sent two 2024 documents to live customers before the cause was found.
  Verified on `/stornos/send` and `/offers/send`; on `/credits/send` and
  `/assignmentConfirmations/send` only the ignored `overrideEmail` is verified,
  since probing the fix there would have risked another live mail. The overlay
  comments record which is which.
- `credit send` takes `fakturaDocumentIds`, not the published `ids` — the API
  says so in its 400.

### Documented

- A send response never tells you who received the mail. `success` means the API
  accepted the call, nothing more; `statusTags[].recipient` and the logbuch entry
  `activity_sent_faktura_document_to_email` are the only proof. Testing a send
  safely needs a document with no address anywhere on it or its customer — and
  `/offers/send` fixes a draft offer as a side effect, so drafts are not the
  harmless choice they look like.

## [0.7.0] - 2026-08-26

### Removed

- `company update`. The route is registered but has no handler behind it —
  `PATCH /company` answers "CompanyController:update is not resolvable", with an
  unchanged body just as much as a changed one, and `PUT` confirms the router
  knows the method ("Must be one of: GET, PATCH"). The command could only ever
  collect its 🟡 confirmation and then fail, so the overlay drops it. Company
  settings are read-only over the API; `company get-info` still reads them.

### Documented

- Orphaned stornos break the document number range, not just `referenceId`. The
  unique index covers the number, and the next one is `max(existing) + 1`, so a
  record the collection keeps but no query returns pins that maximum and every
  further cancel — on any invoice — repeats the same `E11000`. Neither `list`
  (with or without a `documentNumber` filter), `get-distinct-values`, nor
  `search perform-global` reveals it, so there is no id to delete and no way to
  move the counter past it either.
- `settings.<documentType>.nextNumber` is the value the range starts at when the
  prefix rolls over, not the running counter, and it is never advanced. Raising
  it in the web UI is the way out of a jammed range — the API cannot write it,
  the UI can.

## [0.6.0] - 2026-08-16

### Added

- `assignment-confirmations list` finds confirmations that have no collection
  route, by walking the offers they were generated from and reading each one's
  `referencedFakturaDocuments`. `--offer-id` skips the walk. One request per
  offer, since no bulk route exists (~20 s at a few hundred), and any offer
  that cannot be read is reported on stderr rather than silently shortening the
  result. Found all 14 confirmations in a live company across 221 offers.
- `invoice get-referenced-faktura-documents`. The spec documents
  `referencedFakturaDocuments` on six faktura types but not on invoices, where
  the API serves it just the same — verified against a control probe on the
  same resource. It is the second route to an assignment confirmation, since
  the invoice raised from an offer references it too.

## [0.5.0] - 2026-08-15

### Changed

- The docs no longer claim 🔴 cannot be cleared without a terminal. `--confirm`
  has done exactly that since it was added, for a caller with the user's
  explicit go, and four places still said otherwise: two in the skill, the
  `--yes` help text, and the guard's own no-TTY error. That error now names the
  token to pass. Wrong in the dangerous direction — a reader took 🔴 for
  human-enforced and relied on it.
- **Breaking:** `--yes` and `--confirm` are gone from free commands, where they
  cleared nothing and implied a confirmation that never happened. They stay on
  all 152 gated writes; the other 168 keep `--dry-run`. A script passing `--yes`
  to a free command now fails with "no such option" — notably
  `invoice set-canceled`, free since this release. A conformance test pins the
  pairing in both directions.

### Added

- `invoice-storno list`, `count` and `get-distinct-values`. The spec reaches a
  storno only through `/stornos/{id}`, and nothing hands out that id: cancelling
  an invoice creates a storno record behind the scenes while the invoice keeps
  `stornoId: null`. A storno raised in error could therefore be neither found
  nor deleted. The collection turns out to be served but undocumented — verified
  2026-08-15, 200 with 364 records, against a control probe on the same resource
  that reports "Failed to parse Id". Same dead end, and same fix, as the
  `/invoiceReminders/` entry.

### Changed

- `invoice set-canceled` is no longer 🔴 critical, it runs unprompted. Cancelling
  stamps `canceledDate` and removes nothing — the invoice keeps its number and
  stays in the ledger. The critical tier demanded a human at a terminal, which
  blocked every non-interactive caller from an everyday bookkeeping step.

### Fixed

- `invoice set-canceled` works at all. Verified against the live API on
  2026-08-15 by cancelling a real 0 EUR invoice: the published body is wrong
  twice over. The field is `fakturaDocumentIds`, not `ids` (which earns
  "Required parameters are: fakturaDocumentIds"), and `canceledAtDate` is
  mandatory despite being documented as optional and nullable — leaving it out
  makes the API fail with a PHP type error. Corrected in the overlay, and the
  body is now reachable as `pland schema SetInvoicesCanceledRequest`.
- `invoice create` documents `address` as required. Without it the API answers
  "Missing parameters. Required parameters are: customerId, positions, currency,
  issuedOn, address", though upstream lists only the other five.
- The overlay can correct operations and schemas, not just add missing routes.
  A `paths` entry for a documented path replaces that operation; the new
  `schemas` section merges into `components/schemas` per top-level key. Both
  keep the drift guard: an entry that comes to match upstream fails the suite,
  which is when it should be deleted.

- `invoice-reminders list` exists again. The overlay dropped `GET /invoiceReminders/`
  as a route the API does not serve, but a plain GET returns the reminder list — and
  it is the only way to reach a reminder at all, because an invoice carries no
  reminder id, just `remindedDate` and `newestReminderTitle`. Without it, a reminder
  raised in error could be neither found nor deleted. The sibling entries in that
  overlay block (`/surcharges/count`, `/surcharges/distinctValues`,
  `/invoiceReminders/templates`) were re-probed and are correct: they stay removed.

## [0.3.0] - 2026-08-14

### Added

- `--dry-run` now reports the full target URL, not just the request path, so a
  preview tells prod from beta before a write lands in payroll or invoicing. A
  multipart upload also names the file. The output gained a `dry_run: true` marker
  so a caller can tell a preview from an API response.
- `documents upload` accepts `--dry-run`. Being hand-written rather than generated,
  it never passed through the shared hook and was the only one of the 522 commands
  that could write without a preview. A conformance test now fails if any write
  command lacks the flag.
- `batch run --dry-run --json` lists every request the file would send under
  `operations`, each in the same shape a single command's dry run prints. It used
  to report only how many entries there were, which an agent cannot check against
  what it meant to do. The counter moved to `count`.
- `pland batch run --file <json>` runs many operations behind a single risk gate,
  derived as the maximum risk across the file's entries. Prints a plan first,
  continues past individual failures, exits 1 if any entry failed.

### Fixed

- A path argument containing `..` retargeted the request at a different endpoint
  than the one the guard classified. `holiday delete` is 🟢, but
  `pland holiday delete '../../users/<id>'` was sent as `DELETE /users/<id>` — a
  🔴 endpoint — because httpx resolves dot segments client-side. `PlandClient`
  now refuses such a path before the request leaves, which covers every generated
  command, `batch run` and any future caller at once.
- A `Retry-After` header in its HTTP-date form (RFC 7231 allows it) raised
  `ValueError` in the middle of a 429 retry. It is parsed now, and every retry
  delay is clamped to at most 60 s so a large value cannot hang the CLI.
- Confirmation prompts went to stdout, so under `--json` a 🟡 or 🔴 prompt at a
  terminal made the result unparseable. They go to stderr now; the risk tiers and
  the fail-closed no-TTY behaviour are unchanged.
- The last German user-facing strings — two guard prompts and seven `--help`
  texts — are English, completing the sweep started in 849d7d5.
- 42 commands raised `TypeError` on invocation instead of doing anything. The
  generator wrote camelCase identifiers for path parameters (`userId`) while
  Click derives lowercase ones from the argument declaration (`userid`), so the
  value never reached the function. Affected every command with a camelCase path
  parameter, among them `salary get-user-salaries`, `jobs list-for-user`,
  `time-tracking list-from-user`, `users get-by-number` and
  `client upload-documents`. Command names, arguments and help output are
  unchanged — only the generated identifiers.
- `test_generated_conformance.py` now checks that every generated
  `@click.argument` has a matching function parameter. The previous checks
  covered module count, importability and command count, none of which can see
  a signature mismatch.

## [0.2.0] - 2026-08-09

Two silent data-loss bugs in `--all` and a batch of commands that could never
have worked. If you script against this CLI, read the Removed and Fixed
sections — some call sites need adjusting.

### Added

- `openapi.overlay.yaml` — a correction layer over the published spec, for the
  places where `docs.pland.app/openapi.yaml` and the live API disagree.
  `load_spec()` merges it on top; every entry is verified against
  cloud-api.pland.app. See CONTRIBUTING.md.
- 12 endpoints the API serves but does not document: `custom-fields`
  (list/count/get-distinct-values), `exports list`, `pay-type-templates list`
  (the collective-agreement templates from the pland release of 2026-05-22),
  `users get-own`, `absences count`/`count-new`, `tasks count-new`,
  `time-tracking count-new`, plus `customer-objects` and
  `service-report get-distinct-values`.
- Python 3.14 declared as officially supported (CI already tested it, the
  classifier was missing).

### Changed

- **Breaking:** `distinct-values` commands take `--fieldKey` instead of
  `--field`. See Fixed below.
- Dev toolchain and lockfile updated (ruff 0.16, mypy 2.3, pytest 9.1,
  httpx/click stack).
- GitHub Actions raised to current majors (checkout v7, setup-uv v9,
  upload-artifact v7, download-artifact v8, action-gh-release v3).
- Dependabot uses the `uv` ecosystem instead of `pip`, so `uv.lock` is kept
  up to date and not just `pyproject.toml`.
- `mypy` now also covers `src/pland_cli/_codegen` (it was already type-clean).
- Ruff rule selection pinned explicitly (`select = ["E4","E7","E9","F","I"]`).
  Without `select`, CI depended on the tool default, which ruff reshuffles
  between minor releases.

### Removed

- **Breaking:** 19 operations the spec documents but the API does not serve —
  they always ran into a 400. Without `{id}`:
  `absences get-capacity`/`time-frame-check`/`get-types`,
  `complaints get-monitor`, `material-orders get-monitor`,
  `quality-control get-monitor`, `salary get-job-occurrences-without-salaries`,
  `surcharges count`/`get-distinct-values`, and the GET variants of
  `/invoiceReminders/` and `/invoiceReminders/templates` (the API only allows
  POST there). With `{id}`: `absences get-affected-jobs`/`get-replacement-jobs`,
  `complaints generate-response`, `jobs get-target-time`, `articles get-user`,
  `quality-control get-object`/`get-object-manager`, and `salary get-objects`.
  The POST operations on those same paths are untouched.

### Fixed

- `--all` dropped more than half the data. The offset advanced by the
  *requested* page size, but some endpoints cap server-side regardless of
  `limit` (`/salaries/` at 200). With `page_size=500` every round skipped 300
  rows: measured 9800 instead of 24483 records, a 60 % loss. The offset now
  advances by the number of rows actually returned. A page ceiling aborts with
  an error rather than returning a partial result, should a server cap the
  offset and keep handing back the same page.
- Pagination (`--all`/`paginate`) now injects a stable sort
  (`sort={"by":"_id","direction":1}`). Without it the API returns pages in
  non-deterministic order, so records were silently lost despite `_id`
  deduplication (506 of 1705 missing on `/invoices/`). Endpoints that reject
  the sort parameter (400) fall back to the previous behaviour.
- That fallback now triggers on `400` only. Previously any `PlandError` caused
  it — a transient 500 would have silently abandoned the stable sort, bringing
  back the very data loss the injection prevents.
- **Breaking:** `distinct-values` works again. 15 commands sent the required
  parameter as `--field`; the API expects `fieldKey` and answered with
  `Missing parameters`. Affects assignments, complaints, contacts, credit,
  customers, equipment, equipment-types, invoice, invoice-reminders,
  invoice-reminder-templates, invoice-templates, offers, material-orders,
  service-products and banking-transactions.
- `--sort` is documented correctly. The spec gives `name:1` as the example
  throughout, which the API rejects with `Sorting needs by and direction`. The
  correct form is `{"by":"<field>","direction":1}` — verified on all 35 GET
  endpoints carrying a sort parameter. 34 help texts were affected.
- Help texts keep their double quotes. The renderer replaced `"` with `'`,
  which made JSON examples in `--help` output unusable.

[0.10.0]: https://github.com/yell-services/pland-cli/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/yell-services/pland-cli/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/yell-services/pland-cli/compare/v0.7.2...v0.8.0
[0.7.2]: https://github.com/yell-services/pland-cli/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/yell-services/pland-cli/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/yell-services/pland-cli/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/yell-services/pland-cli/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/yell-services/pland-cli/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/yell-services/pland-cli/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/yell-services/pland-cli/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/yell-services/pland-cli/compare/v0.1.0...v0.2.0
