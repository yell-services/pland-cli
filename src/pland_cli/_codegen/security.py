"""Build-Zeit-Klassifizierung schreibender Operationen in Risiko-Stufen.

Stufen: "free" | "confirm" | "critical". Die Logik ist deterministisch aus
(method, path, tag) abgeleitet — Heuristik + kuratierte Tag-Mengen.
"""
from __future__ import annotations

import re

# Stammdaten/Konfiguration: delete/update gilt als unkritisch (leicht neu anlegbar).
# Not here: tax rates, surcharges and holidays, which change the next invoices and payroll.
CONFIG_TAGS = {
    "Activity Types", "Equipment Types", "Task Types",
    "Payment Methods", "Payment Terms", "Service Products",
    "Invoice Templates", "Invoice Reminder Templates", "Articles",
}
# Ressourcen mit Entwurf-Zustand: DELETE ist zustandsabhaengig (Entwurf -> frei)
DRAFTABLE_TAGS = {"Invoice", "Credit", "Offers", "Invoice Storno"}

_READISH = (
    "/preview", "/pdf", "/zip", "/export", "/dashboard", "/overview",
    "capacities", "calculate", "loadcalendar", "loadresources",
    "nextinvoicedatepreview", "getsalarygroups", "checkcapacity",
    "usercapacities", "jobsintimeframe", "letterprice", "/exportsalaryrows",
    "objectexport",
)

# 0.8.0 areas: writes here touch payroll, vacation
# balances, number ranges, signatures, company-wide settings or pland's own
# billing, so a route pland adds under them later is critical without a new rule.
# Found with the dashboard routes: Paula seats are licences pland bills, export
# configs shape the payroll export, a Paula agent carries its billing type, and
# /support is pland's staff area, whose writes act on other companies.
_CRITICAL_AREAS = (
    "/settings", "/company", "/leavenotices", "/absences/holidayclaim",
    "/invoices/einvoiceconfigs", "/paytypetemplates", "/billing", "/pland-products",
    "/subscription", "/upsell", "/client/forms", "/client/sign", "/support",
    "/assistant/seats", "/export-configs",
)
# Accepting or declining an offer through the customer's token link binds the
# customer, like the other client token-link actions (/client/forms, /client/sign).
_CRITICAL_AREA_RE = re.compile(
    r"/users/[^/]+/(contractversions|leave)"
    r"|/forms/[^/]+/signature(/|$)"
    r"|/invoices/[^/]+/corrections(/|$)"
    r"|/absences/([^/]+/)?recalculatepaidtime$"
    r"|/paula/agents/[^/]+$"
    r"|/objects/removearticlefromall(/|$)"
    r"|/client/faktura/offers/[^/]+/(accept|decline)$"
)
# Writes under /company that predate 0.8.0 keep their tier.
_COMPANY_LEGACY = {
    ("post", "/company/companylogo"), ("post", "/company/consenttobankintegration"),
    ("post", "/company/disablecustomemailsettings"), ("post", "/company/emailsettings"),
    ("patch", "/company/info"),
}
# Payroll writes, and bulk variants one tier above their single-item counterpart
# on resources whose other writes stay lower. Removing an article
# from every object's material list sits in _CRITICAL_AREA_RE (its path has an id).
# Demo data writes many sample records into the company's real data: invoices
# that take real numbers, jobs that reach payroll, and no way to take them back.
_CRITICAL_PATHS = {
    "/salaries/lockmany", "/salaries/assigntimetracking", "/surcharges/updatepaytypes",
    "/absences/approve", "/absences/createformultipleusers",
    "/servicereports/settofaktured", "/emails/many", "/articles/defaultmany",
    "/task-automations/setup", "/demo/data",
}
# Floor: mailing a document and copying a template ask first. Rule 1
# would read "/pdf" into .../pdf/email, rule 14 "duplicate" into a template copy.
_TEMPLATE_DUPLICATE = re.compile(r"/templates/[^/]+/duplicate$")


def _confirm_floor(bare: str, last: str) -> bool:
    return last == "email" or bool(_TEMPLATE_DUPLICATE.search(bare))


def _under(p: str, prefix: str) -> bool:
    return p == prefix or p.startswith(prefix + "/")


def classify(method: str, path: str, tag: str) -> str:
    m = method.lower()
    p = path.lower()
    bare = p.rstrip("/")
    last = bare.split("/")[-1]

    # 0) 0.8.0 areas, ahead of every generic rule: rule 1 would read "calculate"
    # into recalculatePaidTime, rule 7 would free a time entry edit and rule 14
    # a create on a resource root (/absences/holidayClaim/). Matched without the
    # trailing slash, which pland puts on some routes and not on others.
    in_area = any(_under(bare, a) for a in _CRITICAL_AREAS) or _CRITICAL_AREA_RE.match(bare)
    if (in_area and (m, bare) not in _COMPANY_LEGACY) or bare in _CRITICAL_PATHS:
        if m == "post" and last.endswith("preview") and not bare.startswith("/support/"):
            return "free"
        if bare.startswith("/leavenotices/") and last == "send":
            return "confirm"
        return "critical"
    # /timetracking/{id} serves GET only today; an edit or delete pland adds later
    # is as critical as the removed customTime/targetTime releases.
    if m in ("patch", "delete") and re.fullmatch(r"/timetracking/\{[^/]+\}", bare):
        return "critical"
    if bare.startswith("/integrations/banking") and (m == "delete" or "delete" in last):
        return "critical"
    # Paula automations act on their own; their bulk deletes stay with rule 8.
    if (_under(bare, "/task-automations") or bare.startswith("/paula/workflows")) \
            and last != "delete":
        return "confirm"

    # The floor returns early, so it would hide a later critical rule; a
    # conformance test pins that it lowers nothing today.
    if _confirm_floor(bare, last):
        return "confirm"

    # 1) Semantisch lesend trotz POST -> free
    if m == "post" and any(k in p for k in _READISH):
        return "free"
    if any(p.endswith(x) for x in ("/preview", "/pdf", "/zip", "/export", "/dashboard")):
        return "free"

    # 2) Notifications: Massenloeschung kritisch, Marker frei
    if "notification" in p:
        if "deleteall" in p or last == "delete":
            return "critical"
        return "free"

    # 3) Triviale Marker / Session-Token -> free
    if any(k in p for k in ("markmessagesasread", "lasttimeactive", "setdevicetoken",
                            "webpushtoken", "clickedlink", "/callback", "/started")):
        return "free"
    if p.endswith("/chat"):
        return "free"

    # 4) Account-Sicherheit -> critical
    if "change-password" in p or "generatepassword" in p or "sendsmstoallusers" in p:
        return "critical"
    if p.startswith("/api_key/") and m in ("delete", "patch"):
        return "critical"

    # 5) Cascade-Enddatum -> critical
    if "setenddate" in p and "andall" in p:
        return "critical"

    # 6) Lohn/Gehalt -> critical
    if tag == "Salary" and (m in ("delete", "patch") or "release" in p):
        return "critical"

    # 7) Zeiterfassung: Freigaben/Storno -> critical; operativ -> free
    if tag == "Time Tracking":
        if any(k in p for k in ("/cancel", "/customtime", "/targettime",
                                "/workingtime", "/uncancel")):
            return "critical"
        return "free"

    # 8) Massen-Schreibvorgaenge
    if last == "delete":
        return "critical"
    if last == "many":
        return "confirm"

    # 9) Users delete
    if tag == "Users" and m == "delete":
        return "critical"
    # A cancel cannot be taken back — there is no un-cancel route — and it raises
    # an InvoiceStorno that outlives a failed attempt. An orphaned one pins the
    # storno number range, after which every cancel in the company dies with
    # E11000; seen 2026-08-26, cleared only by raising the range start in the web
    # UI (then settings nextNumber, since replaced by number ranges). It was
    # briefly free (2026-08-15, "bookkeeping, not destruction"): true of the
    # invoice, not of the collateral. Critical again so an agent cannot fire one
    # unattended. Sits before rule 15, which would otherwise catch it on "setto".
    if p == "/invoices/settocanceled":
        return "critical"

    # 9b) Documents: delete/modify -> critical (no --yes bypass). A real agent
    # test showed the confirm tier gets bypassed via --yes, and documents
    # (Lohn-/SV-Abrechnungen u.a.) brauchen den harten, nur-Mensch-Schutz.
    # Hochladen/Hinzufuegen (POST/upload) bleibt bewusst frei (additiv, harmlos).
    if tag == "Documents" and m in ("delete", "patch"):
        return "critical"

    # 10) Self-Service-Auth (login/forgot/sms) -> free (change-password ist oben kritisch)
    if tag == "Authentication":
        return "free"

    # 11) Konfiguration/Stammdaten -> free (Pay Types ist NICHT enthalten -> faellt zu confirm)
    if tag in CONFIG_TAGS and m in ("delete", "patch", "put"):
        return "free"

    # 12) Logbuch-Chat-Nachrichten -> free
    if tag == "Logbuch":
        return "free"

    # 13) Externer Versand -> confirm
    if any(k in p for k in ("/send", "sendletter", "sendsms", "sendxrechnung",
                            "sendzugferd")) or last.startswith("send"):
        return "confirm"

    # 13b) A webhook sends company records to any URL, an API key opens the whole account:
    # unlike the other creates of rule 14, these two ask first.
    if m == "post" and bare in ("/integrations/webhooks", "/api_key"):
        return "confirm"

    # 14) Create (POST auf Ressourcen-Root o. Standard-Aktionen) -> free
    if m == "post" and (p.endswith("/") or last in (
            "v2", "withassignment", "withurl", "import", "duplicate", "absence", "salary")):
        return "free"

    # 15) Status-Finalisierung -> confirm
    if any(k in p for k in ("setfixed", "settofixed", "setto", "finishorder",
                            "/resolve", "/complete", "/approve", "/decline",
                            "/cancel", "setmultiple", "/match", "/unmatch",
                            "/ignore", "/sign", "setfaktured", "tofaktured")):
        return "confirm"

    # 16/17) DELETE/UPDATE echter Geschaeftsdaten -> confirm
    if m in ("delete", "patch", "put"):
        return "confirm"

    # 18) Remaining POSTs: additive sub-actions -> free, otherwise confirm (fail-safe)
    if m == "post":
        if last in ("location", "profileimage", "companylogo", "members",
                    "removemembers", "subscribe", "unsubscribe", "addmaterial",
                    "material", "adddocuments", "attachdocuments", "upload",
                    "uploaddocuments", "consenttobankintegration", "filter",
                    "createchannel", "sendnote", "sendthread", "pin"):
            return "free"
        return "confirm"

    return "confirm"


def risk_of(method: str, path: str, tag: str) -> str:
    """The tier a generated command and a batch entry enforce.

    classify() reasons about writes and would fall through to its confirm
    fail-safe for reads, so a GET is free — unless a path segment names an
    action: pland's dashboard deletes every banking integration with a GET, and
    a customer's token link accepts or declines an offer with one.
    """
    if method.lower() == "get" and not any(
            seg.lower().startswith(("delete", "accept", "decline")) for seg in path.split("/")):
        return "free"
    return classify(method, path, tag)


def draftable_for(method: str, path: str, tag: str) -> str | None:
    """Tag key for the draft lookup when this is a DELETE on a draftable
    resource; None otherwise. A critical DELETE under such a tag (an e-invoice
    configuration) has no fixDate either and must not pass as a draft."""
    if (method.lower() == "delete" and tag in DRAFTABLE_TAGS and path.rstrip("/").endswith("}")
            and classify(method, path, tag) == "confirm"):
        return tag
    return None
