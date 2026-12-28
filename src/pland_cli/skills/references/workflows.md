# pland — Workflow-Rezepte

Output is JSON whenever stdout is not a terminal; the `--json` below is optional there.

## Find a command you do not know
```bash
pland find urlaubskonto                   # ranked: group, command, method, path, risk, source
pland describe users get-leave-account    # parameters, formats, body, risk, source, example
```

## Keep a big response small
```bash
pland users list --all --fields _id,number            # per item on a list
pland invoice list --sort -issuedOn --limit 20 --fields _id,documentNumber,issuedOn
```

## Preview a write before asking the user
```bash
pland describe absences approve-many                  # risk critical, body {"ids": [...]}
pland absences approve-many --data '{"ids": ["<ABSENCE_ID>"]}' --dry-run
```

## Vacation account of an employee
```bash
pland users get-leave-account <USER_ID> --as-of 2026-12-31   # balance on that day
pland users get-leave-events <USER_ID>                       # bookings on the account
# 409 = the company's leave ledger is off, not a bad request
```

## Payroll data versions of an employee
```bash
pland users get-past-contract-versions <USER_ID> --at 2026-06-30
```

## Number ranges (read; every write is 🔴 and unverified)
```bash
pland company list-number-ranges
```

## What an invoice lacks for an e-invoice
```bash
pland invoice get-missing-einvoice-values <INVOICE_ID>
```

## Monatsstunden eines Objekts
```bash
pland --json salary monthly-report --object-id <id> --year 2024 --month 4
# → Arbeitsstunden des Objekts im Monat, summiert aus den Lohnzeilen (/salaries/): nur Zeiten,
#   die schon in den Lohn freigegeben sind. Was noch offen ist:
pland --json time-tracking in-range --from 2024-04-01 --to 2024-04-30 --unapproved
```

## Abgerechnete Zeiteinträge eines Zeitraums (clientseitig gefiltert)
```bash
pland --json salary for-object --object-id <id> --from 2024-04-01 --to 2024-04-30 | jq 'length'
```

## Zeiteinträge nach Arbeitstag
```bash
# alle Einträge im Zeitraum:
pland --json time-tracking in-range --from 2024-04-01 --to 2024-04-30
# nur nicht freigegebene:
pland --json time-tracking in-range --from 2024-04-01 --to 2024-04-30 --unapproved
```

## Abwesenheiten eines Zeitraums
```bash
pland --json absences in-range --from 2024-04-01 --to 2024-04-30 --approved-only
```

## Aktive Mitarbeiter exportieren
```bash
pland --json users active | jq '.[] | {id: ._id, nr: .number}'
```

## Entwurfs-Rechnungen eines Objekts
```bash
pland --json invoice drafts --object-id <id> | jq '.[]._id'
```

## Dokument an eine Rechnung anhängen
```bash
pland --json documents upload ./rechnung.pdf --kind faktura
# separater Anhang (nicht an Rechnung gemergt):
pland --json documents upload ./anhang.pdf --kind regular --user-id <id>
```

## Stundenlohn einer Lohnart auflösen
```bash
pland --json pay-types wage <PAY_TYPE_ID>
```
