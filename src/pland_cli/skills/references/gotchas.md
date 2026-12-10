# pland — Fallstricke (Detail)

## Unix-Millisekunden
Alle Zeitstempel (`from`, `to`, `dtStart`, `dtEnd`, `trackingJobDate`) sind ms seit Epoch.
Umrechnung: `datetime.timestamp() * 1000`.

Date options convert for you: `--from 2026-04-01 --to 2026-04-30` sends ms, and a bare
date on an upper bound (`to`, `end`, `until` and names ending in them) becomes
23:59:59.999 of that day, Europe/Berlin, on DST days too. Values inside `--data` are sent as
written, so a body still needs ms.

One exception: `jobs get-time-tracking-for --date` is a plain integer (what it means is
unverified), unlike `jobs get-overview --date`, which takes natural dates.

## Unzuverlässige Serverfilter
`from`/`to` an `/salaries/`, `/absences/`, `/timetracking/list` unterschlagen frisch
synchronisierte Einträge. **Lösung:** alle Einträge ziehen (paginiert) und clientseitig
nach dem Datumsfeld filtern. Die enriched Commands tun das bereits — nutze sie statt der
generischen `list`-Commands:

- `pland salary for-object --object-id <id> --from YYYY-MM-DD --to YYYY-MM-DD`
  → abgerechnete Zeiteinträge eines Objekts im Zeitraum.
- `pland time-tracking in-range --from <d> --to <d> [--unapproved]`
  → Zeiteinträge nach Arbeitstag (clientseitig nach `trackingJobDate` gefiltert).
- `pland absences in-range --from <d> --to <d> [--approved-only]`
  → Abwesenheiten im Zeitraum (clientseitig nach `dtStart` gefiltert).

## Ignorierter objectId-Filter (Invoices)
`/invoices/?objectId=…` liefert trotzdem alle Rechnungen der Company. **Lösung:**
`pland invoice drafts --object-id <id>` filtert clientseitig nach `objectId`;
Entwürfe sind Rechnungen ohne `fixDate`.

## Überlappende Pagination
Aufeinanderfolgende Seiten können Einträge doppelt liefern → per `_id` deduplizieren
(macht `--all` / die enriched Commands automatisch).

## Dokument-Typ faktura
`pland documents upload <pdf> --kind faktura` legt das Dokument in
`attachedFakturaDocumentIds` (an Rechnung gemergt); `--kind regular` landet in
`attachedDocumentIds`. GET/DELETE müssen denselben Typ verwenden.

## Invoice-PATCH
Vor einem PATCH die Read-only-Felder strippen: `_id, object, customer, recipient,
assignments, previousInvoices, totals, status, companyId`.

## Fixing an invoice: `fakturaDocumentIds`, and only the day
`pland invoice set-fixed` wants `fakturaDocumentIds` (not `ids`) — the published
spec is wrong, corrected in the overlay. Fetch the body with
`pland schema SetInvoicesFixedRequest`. `fixedAtDate` keeps only the day: sent as
23:59:59, it comes back as 00:00 of the same day.

## Cancelling an invoice: body fields, finality, orphans
`pland invoice set-canceled` wants `fakturaDocumentIds` (not `ids`) and requires
`canceledAtDate` — the published spec is wrong on both counts, corrected in the
overlay. Fetch the body with `pland schema SetInvoicesCanceledRequest`.

A cancel **cannot be taken back**. There is no un-cancel route (only Time
Tracking has `unCancel`), and clearing `canceledDate` via PATCH is accepted and
ignored. The invoice itself survives and keeps its number.

Cancelling creates an `InvoiceStorno` record that the invoice does not link —
`stornoId` stays `null`. `invoice delete` does **not** take it along, so the
record is left orphaned. A unique index on `referenceId` then makes a later
cancel under the same `referenceId` fail with `E11000 duplicate key`. Clean up
via `pland invoice-storno list --all` (match on `referenceId`) and
`pland invoice-storno delete <id>`.

The same orphan can break the number range instead, and that is the worse
failure. The unique index `companyId_1_numberPrefix_1_documentNumber_1` covers
the document number, and the next storno number is `max(existing) + 1`. A
record the collection keeps but no query returns — a half-written storno from a
cancel that died mid-flight — pins that maximum permanently: every further
cancel, on *any* invoice, recomputes the same number and gets `E11000`. Seen
2026-08-26: the blocking number was invisible to `invoice-storno list` (with
and without a `documentNumber` filter), to `get-distinct-values` on `_id` and
on `documentNumber`, and to `search perform-global`. No id means no
`invoice-storno delete`. What worked on 2026-08-26 was raising the storno range's
`nextNumber` past the blocked number in the web UI. `nextNumber` has since gone
(see "Number ranges" below): moving the range start now means the web UI's number
range settings or the new number range routes, and neither has been tried on a
jammed range. Short of that, ask pland support to delete the record.

Quick succession is what breeds these orphans: three `setToCanceled` inside 11
seconds left two behind. `fakturaDocumentIds` is an array — hand every id to one
call. Back-to-back calls race server-side, and each cancel is irreversible, which
is why `invoice set-canceled` is 🔴.

## Sending any faktura document: `overrideEmail` does not override
Four endpoints publish `overrideEmail` — `/stornos/send`, `/offers/send`,
`/credits/send`, `/assignmentConfirmations/send`. The API ignores that name on
every one of them and reads **`sendToEmail`** instead, as `/invoices/sendZugferd`
and `/invoices/sendXRechnung` already do in the published spec.

Ignoring it does not mean failing. What happens next depends on whether the
document can resolve a recipient of its own:

| document has a stored recipient | result with `overrideEmail` |
|---|---|
| no  | nothing is sent, document comes back in `skipped` |
| yes | **the mail goes to the customer** |

That second row is how two 2024 documents reached live customers on 2026-08-26
during a test that was meant to send to an internal address. `overrideEmail`
reads like a safe test switch and is the opposite of one.

**Never judge a send by the response.** `success` only tells you the API
accepted it; it does not tell you *who* received it. Check the recipient:

```
pland --json offers get <id>        # or invoice-storno / credit / …
#   -> statusTags[].recipient is the address it actually went to
pland --json logbuch list-for-chat <doc.chatId>
#   -> activity_sent_faktura_document_to_email, absent when nothing was sent
```

To test a send safely, pick a document where **no** address is resolvable —
neither on the document nor anywhere on the customer. Anything less and a
mistake goes out to a real customer. Note also that `/offers/send` fixes a draft
offer as a side effect, so a draft is not the harmless choice it looks like.

Verified 2026-08-26 on `/stornos/send` and `/offers/send`. For `/credits/send`
and `/assignmentConfirmations/send` only the ignored `overrideEmail` is
verified; `sendToEmail` is carried over from the other two, because every credit
and confirmation in the company has a customer address and probing it would have
risked another live mail.

## Sending a storno: a 200 that sent nothing
`pland invoice-storno create-send` needs `sendToEmail` for the recipient — the
published spec calls it `overrideEmail`, and the API ignores that name. It then
resolves no recipient and still answers 200, with the document listed under
`skipped` rather than `errors`:

```json
{"success": [], "errors": [], "skipped": ["<id>"]}
```

Nothing is sent. The only trace is a `permanent_fail` entry in `statusTags`
whose `recipient` is empty. Read the response: **`skipped` is a failure**, only
`success` means the mail went out. The second check is the logbuch — a real send
writes `activity_sent_faktura_document_to_email`, a skipped one writes nothing:

```
pland --json logbuch list-for-chat <storno.chatId>
```

Verified 2026-08-26 by sending a real storno both ways. `/credits/send`,
`/offers/send` and `/assignmentConfirmations/send` publish `overrideEmail` too
and are likely to behave the same, but that was not exercised — sending is not
something to probe on live customer documents.

Beware the inherited `statusTags`: a fresh storno already carries the `sent` and
`delivered` entries of the invoice it cancels, timestamped when *the invoice*
went out. They say nothing about the storno.

## Number ranges: `nextNumber` is gone, the ranges have their own routes
`settings.<documentType>.nextNumber` no longer exists. The per-document settings
now carry `prefix`, `startNumber`, `minDigits` and `resetYearly`, and number
ranges (Nummernkreise) have routes of their own under `/company/numberRanges`:

```
pland company list-number-ranges        # read: active format, scheduled change, next numbers
pland company preview-number-range      # free: example numbers for a format
pland company save-active-number-range <KEY>      # 🔴
pland company save-scheduled-number-range <KEY>   # 🔴
pland company discard-scheduled-number-range <KEY> # 🔴
pland company accept-number-range-suggestion <KEY> # 🔴
pland company decline-number-range-suggestion <KEY> # 🔴
```

Every write but the preview is 🔴, and none has ever been executed live: the routes are
inferred from the pland dashboard (source `discovered`), and `describe` lists no
body fields for them. Dry-run first and do not guess a body against the live
company.

Before the change (verified 2026-08-26 on invoices and stornos): `nextNumber` was
where the range started when the prefix rolled over, never advanced afterwards,
and the number handed out was `max(existing) + 1`.

## Company settings: no `company update`, but dedicated routes
`PATCH /company` is still unserved — `PUT` answers "Method not allowed. Must be
one of: GET, PATCH" and the PATCH handler does not resolve
(`PlanD\Components\Company\CompanyController:update is not resolvable`), with an
unchanged body just the same. The overlay drops it, so `pland company update`
does not exist; `company get-info` still reads, `company set-info` (🟡) writes
the company info.

Company-wide settings (salary, time tracking, vacation, leave policy, e-invoice
upgrade, access groups) now have routes of their own in the `settings` group.
Their writes are 🔴 and inferred from the dashboard, like the number ranges.

## Reaching a document that has no collection route
`/assignmentConfirmations/` does not exist — there is no collection to list,
and the generator (`pland offers generate-assignment-confirmations`) answers
`{"message": "Assignment confirmations generated"}` without ids. That looks
like a dead end but is not: the id comes from the **offer it was generated
from**.

```
pland --json assignment-confirmations list                  # walks every offer
pland --json assignment-confirmations list --offer-id <ID>  # skips the walk
```

That command does the rounds for you and tags each hit with its `offerId`. It
costs one request per offer (~20 s at a few hundred) because no bulk route
exists, and it warns on stderr if any offer could not be read — a short list
must not read as a complete one. By hand it is two steps:

```
pland --json offers list-referenced-faktura-documents-for <OFFER_ID>
#   -> [{documentType: "invoice", ...}, {documentType: "assignment_confirmation", _id: ...}]
pland --json assignment-confirmations get <CONFIRMATION_ID>
```

`referencedFakturaDocuments` is the general mechanism linking faktura documents
to each other, and every type carries it: a storno points at its invoice, a
credit and an invoice reminder likewise. Reach for it whenever a document type
has no collection of its own. Note `attachedFakturaDocumentIds` on the document
is *not* the same thing and does not hold the related document.

Do not conclude from a missing collection route that a type is unreachable —
check the documents it is generated from first. Verified 2026-08-15: all 11
assignment confirmations in the company were found this way, from 221 offers.

## Discovered commands: undocumented, and their writes never ran
About half the commands (source `discovered`) are undocumented routes. Most come
from the routes the pland dashboard calls, a few GETs from probing the API. Each
route was confirmed live with a GET or the non-existent method `PROBE`, which
never runs a handler, on the date `describe` shows as `verified`. Names,
descriptions and body fields of the dashboard routes are read from the dashboard
code, and **no discovered write has ever been executed**. Learn the body from
`describe`, `pland schema <Name>` and `--dry-run`, never from a real call: a 400
that names a missing field means the write was sent, and had the body been valid
it would have run on the company's real data. A discovered write needs the
user's explicit go-ahead like any other write.

## Jobs v2: the `job` wrapper
`jobs patch` (`PATCH /jobs/{id}/v2`) wants the job fields inside `job`, with the
edit options (`userIds`, `type`, `splitDate`, `exDate`, `changedFrom`,
`changedTo`, `unset`) next to it. Inside `job`, **`targetTime` (seconds, at most
86400) and `iCalendar` are required** — `describe` lists `job` but not what is
required inside it. `iCalendar` is the recurrence of the whole series
(`ICalendarStruct`: `frequency`, `interval`, `dtstart`/`dtend` in epoch ms,
`byDay`, …), so whatever you send replaces it. **Read the job first and send its
current `iCalendar` back unchanged**, and its user in `userIds`, unless the user
means to change the schedule or the assignment. Changing only the target time to
4 h:

```
pland --json jobs view <JOB_ID> --fields targetTime,iCalendar,userId
#   -> {"targetTime": 7200, "iCalendar": {…}, "userId": "<USER_ID>"}
pland jobs patch <JOB_ID> --data '{"job": {"targetTime": 14400, "iCalendar": {"frequency": "WEEKLY", "interval": 1, "dtstart": 1793865600000, "byDay": ["MO"]}}, "userIds": ["<USER_ID>"], "type": "FUTURE"}' --dry-run
```

Put in the `iCalendar` object exactly as the read returned it, every key
included; the one above only shows the shape. Written by hand, `dtstart` is a
number (epoch ms), not a quoted string; pland returns it as a digit string and
accepts that back unchanged.
`userIds` replaces the assigned users; leaving it out unassigns all of them.
`type` FUTURE (the default) can split a recurring series, THIS detaches one
occurrence. `--update-team true` (a query parameter, not a body field) applies
the update to all jobs of the team. Whether
`jobs create` (`POST /jobs/v2`) wants the wrapper too is unverified; its spec
and `describe` still show flat fields.

## Leave ledger off: 409
The vacation account routes (`/users/{id}/leave*`: `users get-leave-account`,
`users get-leave-events`, `users create-leave-correction`, …) and the leave
notices (`/leaveNotices*`) answer 409 while the company's leave ledger is off.
That is the feature switch, not a bad request.

## Paula off: 403
Paula assistant routes answer 403 "Assistant not enabled" when the company has
no Paula assistant. They stay in the CLI because the dashboard calls them.

## Gone in 0.8.0
The complaints routes (`/complaints/*`, `/users/{id}/complaints`) are no longer
served, and the `complaints` group is gone with them. So are the four
`time-tracking release-by-*` commands (`customTime`, `customTimeByAdmin`,
`targetTime`, `workingTime`); a time entry goes into payroll with
`salary release-using-time-tracking` (🔴). `PATCH /timetracking/{id}` does not
exist either — the route serves GET only (`time-tracking get-timesheet`). The
CHANGELOG lists all 34 removed commands.

## Invoice reminder templates need the trailing slash
`/invoiceReminders/templates/` lists and creates; without the slash the API
falls into `/invoiceReminders/{id}`. `invoice-reminder-templates list|create`
use the slash path, and `create` is free (no confirmation), like the other
template writes.

## Document templates vs. form templates
`templates *` (`/templates/*`) are document templates filled from records
(objects, jobs). Form templates live under `/forms/templates/*`:
`forms list-templates`, `forms create-template`, `forms list-system-templates`, …

## Free GETs with side effects
Reads ask for no confirmation, but some GETs do more than read:

- `banking sync-fin-api-transactions` imports new bank transactions from finAPI;
  `banking start-background-update` refreshes every bank connection.
- `settings announce-*-einvoice-recheck` make pland recheck the e-invoice
  readiness of a record.
- `templates download` with `--send-copy-to-email` also mails a copy of the
  filled document (what value the option takes is unverified).

Three GETs act and are gated as 🔴: `banking delete-all-integrations` deletes
every bank connection, and `client accept-offer` / `client decline-offer` accept
or decline an offer on the customer's behalf (the customer's token link, with
the offer id and the customer's ZIP code).

## Error messages: where the cause is
API errors: pland's error `message` is always "There was an error :/". The cause
is in `errors[].message`, which the CLI puts into `error.detail` (pland's full
body is under `error.raw`).

Errors the CLI raises itself (no API key, unknown option, missing argument,
refused confirmation) have `"status": null` and the message in `error.title`;
`error.detail` is empty or a hint such as "Try 'pland … --help'". `describe` and
`schema` with an unknown name answer `"status": 404`, exit 2, with the name in
`detail`.

## Schutzlayer für Schreibvorgänge
DELETE/PATCH auf kritische Daten sind 🟡/🔴 markiert und verlangen Bestätigung.
Entwürfe (Rechnungen/Angebote ohne `fixDate`) werden automatisch als unkritisch
behandelt. Audit-Log: `~/.local/state/pland/audit.jsonl`.
