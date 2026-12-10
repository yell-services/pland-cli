"""One-line help for every generated group, and the hidden names a group also answers to.

Hand-written from what each group's operations do. A new tag in the spec fails
generation until it has an entry in GROUP_HELP. No double quotes in the texts:
they become docstrings.
"""

GROUP_HELP: dict[str, str] = {
    "absences": "Absences (Abwesenheiten): vacation and sick leave, approval, replacements, "
                "vacation entitlements, statistics.",
    "activity-types": "Activity types (Tätigkeiten): categories of work assigned to jobs.",
    "api-keys": "API keys of the company: list, create, rotate, expire.",
    "articles": "Articles (Artikel, Material): stock, default articles per budget, "
                "material for objects.",
    "assets": "Secure, time-limited URL for a stored file (asset).",
    "assignment-confirmations": "Assignment confirmations (Auftragsbestätigungen): create, PDF, "
                                "send by email or letter.",
    "assignments": "Assignments (Aufträge): customer orders with their jobs, prices, "
                   "recurring invoices and costs.",
    "assistant": "Paula, the AI chat assistant: chats, messages, approvals, seats, WhatsApp link.",
    "authentication": "Login, SMS codes and password reset or change of a pland user.",
    "banking": "Bank connections via finAPI (Bankanbindung): link accounts, refresh, "
               "import transactions.",
    "banking-transactions": "Bank transactions (Kontoumsätze): list, match to invoices, ignore, "
                            "senders.",
    "billing": "The company's own pland subscription: plans, payment methods, Paula usage, "
               "checkout.",
    "building-keys": "Building keys (Schlüsselverwaltung) held for customer objects, "
                     "and who holds each key.",
    "calls": "Phone calls Paula, the AI phone assistant, answered: list, read state, rating.",
    "chat-legacy": "Old Stream chat channels: token, create, members, invite SMS; "
                   "messages are in logbuch.",
    "client": "Public customer portal routes (Kundenportal): accept offers, complaints, "
              "shared forms, signatures.",
    "company": "Company data (Firmendaten), logo, email settings and number ranges "
               "(Nummernkreise).",
    "contacts": "Contacts (Ansprechpartner) of customers, objects and jobs, and contact groups.",
    "credit": "Credit notes (Gutschriften): create, PDF, XRechnung and ZUGFeRD, send.",
    "custom-fields": "Custom field definitions (Zusatzfelder) for records.",
    "customer-objects": "Customer objects (Objekte; API path objects): the sites served, "
                        "with material, managers, tags.",
    "customers": "Customers (Kunden): master data, end date, documentation.",
    "demo": "pland demo companies and sample data; writes sample records into the company.",
    "documents": "Documents (Dokumente) of records: upload, search, tags, automatic analysis.",
    "email-accounts": "Connected email accounts: connect, signatures, writing style, sharing.",
    "emails": "Emails of connected mailboxes: read, threads, send, reply, Paula drafts, "
              "attachments.",
    "entity-memory": "Rules Paula remembers per entity type.",
    "equipment": "Equipment (Geräte, Maschinen): master data and chat.",
    "equipment-types": "Equipment types (Gerätetypen).",
    "export-configs": "Payroll export configurations (e.g. DATEV Lohn): how salary data "
                      "is exported.",
    "exports": "Background exports (Exportliste), e.g. invoice ZIPs and payroll exports: "
               "state, accept, cancel.",
    "forms": "Forms and form templates (Formulare, Checklisten): fill, sign, share, PDF.",
    "history": "Change history of an invoicing document (invoice, credit note, offer).",
    "holiday": "Public holidays (Feiertage): list, import, edit.",
    "implementation": "Onboarding progress (Einführung) of all users: invited, logged in, "
                      "assigned to jobs.",
    "invoice": "Invoices (Rechnungen): create, finalize, PDF, send, cancel, "
               "e-invoice (XRechnung, ZUGFeRD) configurations.",
    "invoice-reminder-templates": "Templates for payment reminders (Mahnvorlagen).",
    "invoice-reminders": "Payment reminders (Mahnungen): create from invoices, PDF, send.",
    "invoice-storno": "Cancellation invoices (Stornorechnungen; API path stornos): PDF, "
                      "XRechnung and ZUGFeRD, send.",
    "invoice-templates": "Invoice templates (Rechnungsvorlagen).",
    "jobs": "Jobs (Einsätze): scheduled work per employee and object, calendar, open jobs, "
            "target times.",
    "leave-notices": "Leave notices: tell employees about remaining vacation and when it expires "
                     "(Urlaubsverfall).",
    "logbuch": "Logbuch, the record chat: messages, notes, threads, pins, subscribers.",
    "maps": "Route maps: best order of stops, resolve points, render a map.",
    "material-orders": "Material orders (Materialbestellungen; API path orders): items, budget, "
                       "PDF, mark as finished.",
    "notifications": "In-app notifications (Benachrichtigungen) of the current user: list, count, "
                     "read state.",
    "nps": "pland's own NPS survey: answer or skip.",
    "offers": "Offers (Angebote): create, PDF, send, accept or decline, link to assignments "
              "and invoices.",
    "paula": "Paula phone assistant setup: agents, workflows, opening hours, connectors.",
    "pay-type-templates": "Ready-made pay type templates (Lohnarten-Vorlagen): preview and apply.",
    "pay-types": "Pay types (Lohnarten) for salaries and absences.",
    "payment-methods": "Payment methods (Zahlungsarten).",
    "payment-terms": "Payment terms (Zahlungsbedingungen).",
    "payments": "Payments (Zahlungseingänge) booked against invoices.",
    "pland-products": "pland staff only: book or cancel pland products and demo invitations "
                      "for a company.",
    "push-notifications": "Push notifications of the current user: list, mark read, delete.",
    "qr": "Render text as a QR code.",
    "quality-control": "Quality control (Qualitätskontrolle): assessments of objects, with images.",
    "rule-suggestions": "Rules Paula suggested from earlier decisions: accept or dismiss.",
    "salary": "Payroll rows (Lohn) per employee and job: hours, wages, release, lock, export.",
    "search": "Global search across all record types.",
    "service-products": "Service products (Leistungen): products billed by time or effort, "
                        "with a wage cost factor.",
    "service-report": "Service reports (Leistungsnachweise; API path serviceReports): create, "
                      "sign, PDF, send, invoice.",
    "settings": "Company settings: e-invoice upgrade, direct debit, leave policy and migration, "
                "access groups, time tracking.",
    "signals": "Signals: things Paula noticed in the company's data that need attention.",
    "signing": "Digital signatures (Unterschriften) on jobs and assignments.",
    "sms": "Callbacks for the SMS provider (status, clicked link); not for sending.",
    "subscription": "pland staff only: schedule a soft or full block of a company's account.",
    "suppliers": "Suppliers (Lieferanten).",
    "support": "pland staff only: companies, Paula billing and token prices, registries, "
               "review tools.",
    "surcharges": "Surcharges (Zuschläge): extra pay rules by time, activity type or holiday.",
    "task-automations": "Paula automations: tasks Paula runs on its own, schedules, trial runs, "
                        "limits.",
    "task-runs": "Runs of Paula automations: approve, answer, snooze, discard.",
    "task-types": "Task types (Aufgabentypen).",
    "tasks": "Tasks (Aufgaben): status, completion, kanban board, task templates.",
    "tax-rates": "Tax rates (Steuersätze) and the default rate.",
    "team-chats": "Team chats: people and groups to add, Paula suggestions, voice transcription.",
    "templates": "Document templates (Vorlagen), and documents generated from them.",
    "time-tracking": "Time tracking (Zeiterfassung): start, stop, entries per user or job, "
                     "approval state.",
    "upload": "Uploads: images, CSV imports, camt bank statements.",
    "upsell": "Interest in pland products, for pland's sales; books nothing.",
    "users": "Employees (Mitarbeiter): master data, contract and payroll data versions "
             "(Vertrags- und Lohndaten), vacation account (Urlaubskonto), tags.",
    "webhooks": "Webhooks: list, create, update, delete.",
    "webinars": "pland's webinars.",
    "wrapper-templates": "Tour templates (Tourvorlagen; called wrapper templates in the API).",
    "wrappers": "Tours (Touren; called wrappers in the API): jobs one team does on one date.",
}

# Alias (kebab form) -> group: API path segments that differ from the group name,
# and domain words agents type. Never listed in --help.
GROUP_ALIASES: dict[str, str] = {
    "api-key": "api-keys",
    "chat": "logbuch",  # chat-legacy shares /chat but holds only the old channel routes
    "credits": "credit",
    "employees": "users",
    "equipment-type": "equipment-types",
    "forgot": "authentication",
    "holidays": "holiday",
    "invoices": "invoice",
    "objects": "customer-objects",
    "orders": "material-orders",
    "salaries": "salary",
    "senders": "banking-transactions",
    "service-reports": "service-report",
    "stornos": "invoice-storno",
    "timetracking": "time-tracking",
    "tour-templates": "wrapper-templates",
    "tours": "wrappers",
    "transactions": "banking-transactions",
}
