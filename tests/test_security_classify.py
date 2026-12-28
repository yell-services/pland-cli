import pytest

from pland_cli._codegen.security import classify, draftable_for, risk_of


@pytest.mark.parametrize("method,path,tag,expected", [
    # critical
    ("delete", "/salaries/{id}", "Salary", "critical"),
    ("post", "/salaries/releaseWithJob", "Salary", "critical"),
    ("post", "/timetracking/{id}/cancel", "Time Tracking", "critical"),
    ("delete", "/users/{id}", "Users", "critical"),
    ("post", "/users/{id}/generatePassword", "Users", "critical"),
    ("post", "/users/{id}/setEndDateForUserAndAllJobsOfUser", "Users", "critical"),
    ("delete", "/notification/v2/deleteAll", "Push Notifications", "critical"),
    ("post", "/tasks/delete", "Tasks", "critical"),
    ("delete", "/api_key/{keyId}", "API Keys", "critical"),
    ("post", "/account/change-password", "Authentication", "critical"),
    ("delete", "/documents/{id}", "Documents", "critical"),
    ("patch", "/documents/{id}", "Documents", "critical"),
    # confirm
    ("delete", "/absences/{id}", "Absences", "confirm"),
    ("patch", "/customers/{id}", "Customers", "confirm"),
    ("post", "/offers/send", "Offers", "confirm"),
    ("post", "/invoices/setFixed", "Invoice", "confirm"),
    ("patch", "/users/many", "Users", "confirm"),
    ("delete", "/payTypes/{id}", "Pay Types", "confirm"),
    ("delete", "/taxRates/{id}", "Tax Rates", "confirm"),
    ("patch", "/surcharges/{id}", "Surcharges", "confirm"),
    ("patch", "/holidays/{id}", "Holiday", "confirm"),
    ("post", "/integrations/webhooks/", "Webhooks", "confirm"),
    ("post", "/api_key/", "API Keys", "confirm"),
    # free
    ("post", "/invoices/", "Invoice", "free"),
    ("post", "/offers/preview", "Offers", "free"),
    ("delete", "/paymentTerms/{id}", "Payment Terms", "free"),
    ("post", "/timetracking/start", "Time Tracking", "free"),
    ("post", "/notification/v2/read", "Push Notifications", "free"),
    ("post", "/auth/login", "Authentication", "free"),
    ("post", "/salaries/objectExport", "Salary", "free"),
    # Cancelling only stamps canceledDate on the invoice, but it is irreversible
    # and the storno it raises can orphan and block the whole number range, so
    # critical it is. The rule has to win over rule 15, which matches the "setto"
    # in the path and would otherwise make it confirm.
    ("post", "/invoices/setToCanceled", "Invoice", "critical"),
    # 0.8.0 areas: payroll, vacation balances, number
    # ranges, signatures, company-wide settings and pland's own billing.
    ("post", "/users/{id}/contractVersions", "Users", "critical"),
    ("patch", "/users/{id}/contractVersions/{vid}", "Users", "critical"),
    ("delete", "/users/{id}/contractVersions/{vid}", "Users", "critical"),
    ("post", "/users/{id}/contractVersions/leavePreview", "Users", "free"),
    ("post", "/settings/salary", "Settings", "critical"),
    ("post", "/settings/timeTracking", "Settings", "critical"),
    ("post", "/payTypeTemplates/apply", "Pay Type Templates", "critical"),
    ("post", "/salaries/lockMany", "Salary", "critical"),
    ("post", "/salaries/assignTimeTracking", "Salary", "critical"),
    ("post", "/surcharges/updatePayTypes", "Surcharges", "critical"),
    ("patch", "/timetracking/{id}", "Time Tracking", "critical"),
    ("delete", "/timetracking/{id}", "Time Tracking", "critical"),
    ("post", "/users/{id}/leaveEvents", "Users", "critical"),
    ("post", "/users/{id}/leaveEvents/{eid}/reverse", "Users", "critical"),
    ("post", "/leaveNotices/send", "Leave Notices", "confirm"),
    ("post", "/absences/holidayClaim/", "Absences", "critical"),
    ("put", "/settings/leave", "Settings", "critical"),
    ("post", "/settings/leavePolicy", "Settings", "critical"),
    ("post", "/absences/{id}/recalculatePaidTime", "Absences", "critical"),
    ("post", "/absences/approve", "Absences", "critical"),
    ("post", "/absences/createForMultipleUsers", "Absences", "critical"),
    ("put", "/company/numberRanges/{key}/active", "Company", "critical"),
    ("post", "/company/numberRanges/preview", "Company", "free"),
    ("post", "/invoices/{id}/corrections", "Invoice", "critical"),
    ("post", "/invoices/eInvoiceConfigs/", "Invoice", "critical"),
    ("post", "/settings/eInvoiceUpgrade/directDebit/creditorId", "Settings", "critical"),
    ("post", "/forms/{id}/signature/sign-in-person", "Forms", "critical"),
    ("post", "/forms/{id}/signature/revoke", "Forms", "critical"),
    ("delete", "/integrations/banking/connections/{id}", "Integrations", "critical"),
    ("post", "/billing/seats", "Billing", "critical"),
    ("post", "/pland-products/{id}/activate", "Pland Products", "critical"),
    ("post", "/client/sign/{token}", "Client", "critical"),
    ("post", "/client/forms/{token}/submit", "Client", "critical"),
    ("post", "/task-automations/", "Task Automations", "confirm"),
    # Rule cases beyond the known routes: a delete-all banking route, a Paula
    # workflow create that rule 14 would otherwise free.
    ("post", "/integrations/banking/deleteAll", "Integrations", "critical"),
    ("post", "/paula/workflows/", "Paula", "confirm"),
    # Paula bulk deletes stay critical (rule 8), not the Paula confirm.
    ("post", "/task-automations/delete", "Task Automations", "critical"),
    ("post", "/paula/workflows/delete", "Paula", "critical"),
    # Trailing-slash variants must not slip past the 0.8.0 rules.
    ("post", "/absences/{id}/recalculatePaidTime/", "Absences", "critical"),
    ("post", "/salaries/lockMany/", "Salary", "critical"),
    ("patch", "/timetracking/{id}/", "Time Tracking", "critical"),
    # The dashboard's real delete-all banking route is a GET; risk_of() hands
    # GETs with a delete segment to classify().
    ("get", "/integrations/banking/deleteAllBankingIntegrations", "Banking", "critical"),
    # pland's staff area acts on other companies, partly on what they pay pland;
    # its previews stay gated too.
    ("post", "/support/{id}/paula/grant-tokens", "Support", "critical"),
    ("patch", "/support/token-billing/policy", "Support", "critical"),
    ("post", "/support/initdata", "Support", "critical"),
    ("post", "/support/companies/{id}/billing-references/{action}/preview", "Support",
     "critical"),
    # Paula seats are licences pland bills; a Paula agent carries its billing type.
    ("post", "/assistant/seats/", "Assistant", "critical"),
    ("delete", "/assistant/seats/{id}", "Assistant", "critical"),
    ("patch", "/paula/agents/{id}", "Paula", "critical"),
    ("patch", "/paula/agents/{id}/consent", "Paula", "confirm"),
    # Export configurations shape the payroll export (DATEV Lohn).
    ("post", "/export-configs/", "Export Configs", "critical"),
    ("patch", "/export-configs/{id}", "Export Configs", "critical"),
    # Floor: mailing a document and copying a template ask first. Rule 1
    # would read "/pdf" into the first, rule 14 "duplicate" into the second.
    ("post", "/forms/{id}/pdf/email", "Forms", "confirm"),
    ("post", "/forms/templates/{id}/duplicate", "Forms", "confirm"),
    # A bulk variant sits one tier above its single-item counterpart.
    ("post", "/serviceReports/setToFaktured", "ServiceReport", "critical"),
    ("patch", "/emails/many", "Emails", "critical"),
    ("post", "/objects/removeArticleFromAll/{id}", "Customer Objects", "critical"),
    ("post", "/articles/defaultMany", "Articles", "critical"),
    # Bulk create of Paula automations: critical, not the Paula confirm cap.
    ("post", "/task-automations/setup", "Task Automations", "critical"),
    # Demo data lands in the company's real data and cannot be taken back.
    ("post", "/demo/data", "Demo", "critical"),
    # A customer's token link accepts or declines an offer on their behalf, with a GET.
    ("get", "/client/faktura/offers/{id}/accept", "Client", "critical"),
    ("get", "/client/faktura/offers/{id}/decline", "Client", "critical"),
])
def test_classify(method, path, tag, expected):
    assert classify(method, path, tag) == expected

def test_risk_of_frees_reads_unless_they_act():
    assert risk_of("get", "/salaries/{id}", "Salary") == "free"
    assert risk_of("get", "/integrations/banking/deleteAllBankingIntegrations",
                   "Banking") == "critical"
    assert risk_of("get", "/client/faktura/offers/{id}/accept", "Client") == "critical"
    assert risk_of("get", "/client/faktura/offers/{id}/decline", "Client") == "critical"
    # the client's own offer view stays a free read
    assert risk_of("get", "/client/faktura/offers/{id}", "Client") == "free"
    assert risk_of("delete", "/salaries/{id}", "Salary") == "critical"


def test_draftable_only_for_draftable_deletes():
    assert draftable_for("delete", "/invoices/{id}", "Invoice") == "Invoice"
    assert draftable_for("delete", "/offers/{id}", "Offers") == "Offers"
    assert draftable_for("patch", "/invoices/{id}", "Invoice") is None
    assert draftable_for("delete", "/users/{id}", "Users") is None
    assert draftable_for("delete", "/invoices/eInvoiceConfigs/{id}", "Invoice") is None
