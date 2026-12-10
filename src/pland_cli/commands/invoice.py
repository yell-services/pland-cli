"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("invoice", cls=ResourceGroup, short_help="Invoices (Rechnungen): create, finalize, PDF, send, cancel, e-invoice (XRechnung, ZUGFeRD) configurations.")
def invoice_group():
    """Invoices (Rechnungen): create, finalize, PDF, send, cancel, e-invoice (XRechnung, ZUGFeRD) configurations."""
    pass

@invoice_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
@click.option("--invoice-type-of", "--invoiceTypeOf", "invoiceTypeOf", default=None, help="")
@click.option("--assignment-ids", "--assignmentIds", "assignmentIds", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--invoice-by-reminder-template", "--invoiceByReminderTemplate", "invoiceByReminderTemplate", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--name", "name", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--customer", "customer", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--object-ids-by-tag", "--objectIdsByTag", "objectIdsByTag", default=None, help="")
@click.option("--status-tags", "--statusTags", "statusTags", default=None, help="")
@click.option("--reference-ids", "--referenceIds", "referenceIds", default=None, help="")
@click.option("--faktura-documents", "--fakturaDocuments", "fakturaDocuments", default=None, help="")
@click.option("--issued-on-from", "--issuedOnFrom", "issuedOnFrom", default=None, help="")
@click.option("--issued-on-to", "--issuedOnTo", "issuedOnTo", default=None, help="")
@click.option("--document-number", "--documentNumber", "documentNumber", default=None, help="")
@click.option("--faktura-document-names", "--fakturaDocumentNames", "fakturaDocumentNames", default=None, help="")
@click.option("--document-prefix", "--documentPrefix", "documentPrefix", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_list(ctx, limit, offset, sort, invoiceTypeOf, assignmentIds, activityTypeId, invoiceByReminderTemplate, status, name, ids, customer, objectIds, objectIdsByTag, statusTags, referenceIds, fakturaDocuments, issuedOnFrom, issuedOnTo, documentNumber, fakturaDocumentNames, documentPrefix, generalField, fetch_all, extra_params):
    """List invoices

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/",
        query={"limit": limit, "offset": offset, "sort": sort, "invoiceTypeOf": invoiceTypeOf, "assignmentIds": assignmentIds, "activityTypeId": activityTypeId, "invoiceByReminderTemplate": invoiceByReminderTemplate, "status": status, "name": name, "ids": ids, "customer": customer, "objectIds": objectIds, "objectIdsByTag": objectIdsByTag, "statusTags": statusTags, "referenceIds": referenceIds, "fakturaDocuments": fakturaDocuments, "issuedOnFrom": issuedOnFrom, "issuedOnTo": issuedOnTo, "documentNumber": documentNumber, "fakturaDocumentNames": fakturaDocumentNames, "documentPrefix": documentPrefix, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_create(ctx, data, dry_run, extra_params):
    """Create invoice

    Body fields (--data JSON): documentType (string, required), positions (array, required), customerId (string, required), referenceId (string, required), issuedOn (string, required), currency (string, required), address (AddressStruct, required), invoiceType (string, required), documentName (string, required), chatId (string), documentNumber (integer), useRappenrundung (boolean), objectId (string), statusTags (array), recipientId (string), ccRecipientIds (array), letterIds (array), numberPrefix (string), headerText (string), footerText (string), backgroundImageUrl (string), emailSubject (string), emailBody (string), attachedFakturaDocumentIds (array), attachedDocumentIds (array), … and 18 more

    Full schema: pland schema Invoice

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("get-last-number")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_last_number(ctx, fetch_all, extra_params):
    """Get last invoice number

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/lastNumber",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("count")
@click.option("--invoice-type-of", "--invoiceTypeOf", "invoiceTypeOf", default=None, help="")
@click.option("--assignment-ids", "--assignmentIds", "assignmentIds", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--invoice-by-reminder-template", "--invoiceByReminderTemplate", "invoiceByReminderTemplate", default=None, help="")
@click.option("--status", "status", default=None, help="")
@click.option("--name", "name", default=None, help="")
@click.option("--ids", "ids", default=None, help="")
@click.option("--customer", "customer", default=None, help="")
@click.option("--object-ids", "--objectIds", "objectIds", default=None, help="")
@click.option("--object-ids-by-tag", "--objectIdsByTag", "objectIdsByTag", default=None, help="")
@click.option("--status-tags", "--statusTags", "statusTags", default=None, help="")
@click.option("--reference-ids", "--referenceIds", "referenceIds", default=None, help="")
@click.option("--faktura-documents", "--fakturaDocuments", "fakturaDocuments", default=None, help="")
@click.option("--issued-on-from", "--issuedOnFrom", "issuedOnFrom", default=None, help="")
@click.option("--issued-on-to", "--issuedOnTo", "issuedOnTo", default=None, help="")
@click.option("--document-number", "--documentNumber", "documentNumber", default=None, help="")
@click.option("--faktura-document-names", "--fakturaDocumentNames", "fakturaDocumentNames", default=None, help="")
@click.option("--document-prefix", "--documentPrefix", "documentPrefix", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_count(ctx, invoiceTypeOf, assignmentIds, activityTypeId, invoiceByReminderTemplate, status, name, ids, customer, objectIds, objectIdsByTag, statusTags, referenceIds, fakturaDocuments, issuedOnFrom, issuedOnTo, documentNumber, fakturaDocumentNames, documentPrefix, generalField, fetch_all, extra_params):
    """Count invoices

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/count",
        query={"invoiceTypeOf": invoiceTypeOf, "assignmentIds": assignmentIds, "activityTypeId": activityTypeId, "invoiceByReminderTemplate": invoiceByReminderTemplate, "status": status, "name": name, "ids": ids, "customer": customer, "objectIds": objectIds, "objectIdsByTag": objectIdsByTag, "statusTags": statusTags, "referenceIds": referenceIds, "fakturaDocuments": fakturaDocuments, "issuedOnFrom": issuedOnFrom, "issuedOnTo": issuedOnTo, "documentNumber": documentNumber, "fakturaDocumentNames": fakturaDocumentNames, "documentPrefix": documentPrefix, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("get-distinct-values")
@click.option("--field-key", "--fieldKey", "fieldKey", required=True, help="Field name to get distinct values for")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_distinct_values(ctx, fieldKey, fetch_all, extra_params):
    """Get distinct field values

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/distinctValues",
        query={"fieldKey": fieldKey}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get(ctx, id, extra_params):
    """Get invoice by ID

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("delete", short_help="🟡 Delete invoice")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete invoice

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/invoices/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable="Invoice", assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("update", short_help="🟡 Update invoice")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update invoice

    Body fields (--data JSON): documentType (string, required), positions (array, required), customerId (string, required), referenceId (string, required), issuedOn (string, required), currency (string, required), address (AddressStruct, required), invoiceType (string, required), documentName (string, required), chatId (string), documentNumber (integer), useRappenrundung (boolean), objectId (string), statusTags (array), recipientId (string), ccRecipientIds (array), letterIds (array), numberPrefix (string), headerText (string), footerText (string), backgroundImageUrl (string), emailSubject (string), emailBody (string), attachedFakturaDocumentIds (array), attachedDocumentIds (array), … and 18 more

    Full schema: pland schema Invoice

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/invoices/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("set-fixed", short_help="🟡 Set invoices to fixed status")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_set_fixed(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Set invoices to fixed status

    Body fields (--data JSON): fakturaDocumentIds (array, required), fixedAtDate (integer)

    Full schema: pland schema SetInvoicesFixedRequest

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/setFixed",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("set-canceled", short_help="🔴 Cancel invoices")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_set_canceled(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Cancel invoices

    Body fields (--data JSON): fakturaDocumentIds (array, required), canceledAtDate (integer, required)

    Full schema: pland schema SetInvoicesCanceledRequest

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/setToCanceled",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("link-to-credit", short_help="🟡 Link invoice to credit")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_link_to_credit(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Link invoice to credit

    Body fields (--data JSON): creditId (string, required)

    Full schema: pland describe invoice link-to-credit

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/createCredit",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("link-to-reminder", short_help="🟡 Link invoice to reminder")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_link_to_reminder(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Link invoice to reminder

    Body fields (--data JSON): invoiceReminderId (string, required)

    Full schema: pland describe invoice link-to-reminder

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/createInvoiceReminder",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("get-transactions")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_transactions(ctx, id, extra_params):
    """Get matching transactions for invoice

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/" + id + "/transactions",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("generate-multiple-zugferd-pdfs", short_help="🟡 Generate ZUGFeRD PDFs for multiple invoices")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_multiple_zugferd_pdfs(ctx, data, output, dry_run, assume_yes, confirm_token, extra_params):
    """Generate ZUGFeRD PDFs for multiple invoices

    Body fields (--data JSON): ids (array, required)

    Full schema: pland describe invoice generate-multiple-zugferd-pdfs

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/generateZugferdPdfs",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("generate-single-zugferd-pdf", short_help="🟡 Generate ZUGFeRD PDF for invoice")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_single_zugferd_pdf(ctx, data, output, dry_run, assume_yes, confirm_token, extra_params):
    """Generate ZUGFeRD PDF for invoice

    Body fields (--data JSON): ids (array, required), setToDelivered (boolean, required)

    Full schema: pland describe invoice generate-single-zugferd-pdf

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/generateZugferdPdf",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("export")
@click.option("--from", "from_", required=True, type=Timestamp(), help="Start date for export (UTC timestamp in milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--to", "to", required=True, type=Timestamp(upper=True), help="End date for export (UTC timestamp in milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_export(ctx, from_, to, data, output, dry_run, extra_params):
    """Export invoices

    Body fields (--data JSON): rowExportSettings (object, required), exportEmail (string)

    Full schema: pland describe invoice export

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/export",
        query={"from": from_, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("send-with-zugferd", short_help="🟡 Send invoices with ZUGFeRD attachments")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_send_with_zugferd(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send invoices with ZUGFeRD attachments

    Body fields (--data JSON): invoiceIds (array, required), sendToEmail (string)

    Full schema: pland describe invoice send-with-zugferd

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/sendZugferd",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("send-with-xrechnung", short_help="🟡 Send invoices with XRechnung attachments")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_send_with_xrechnung(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send invoices with XRechnung attachments

    Body fields (--data JSON): invoiceIds (array, required), xInvoiceInfo (object, required), sendToEmail (string)

    Full schema: pland describe invoice send-with-xrechnung

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/sendXRechnung",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("generate-xinvoice-xml", short_help="🟡 Generate XRechnung XML for invoice")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_xinvoice_xml(ctx, data, output, dry_run, assume_yes, confirm_token, extra_params):
    """Generate XRechnung XML for invoice

    Body fields (--data JSON): ids (array, required), xInvoiceInfo (object, required)

    Full schema: pland describe invoice generate-xinvoice-xml

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/generateXInvoice",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("generate-remaining-payments", short_help="🟡 Generate remaining payments for invoices")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_remaining_payments(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Generate remaining payments for invoices

    Body fields (--data JSON): ids (array, required), paymentDate (integer), paymentMethodId (string)

    Full schema: pland describe invoice generate-remaining-payments

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/generateRemainingPayments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("get-dashboard-data")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_dashboard_data(ctx, data, dry_run, extra_params):
    """Get invoice dashboard data

    Body fields (--data JSON): timeFrame (object, required)

    Full schema: pland describe invoice get-dashboard-data

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/dashboard",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("delete-many", short_help="🔴 Delete several invoices")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_delete_many(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete several invoices

    Body fields (--data JSON): ids (array)

    Full schema: pland describe invoice delete-many

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/delete",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("duplicate")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_duplicate(ctx, data, dry_run, extra_params):
    """Duplicate several invoices

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice duplicate

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/duplicate",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("list-einvoice-configs")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on any field (GeneralFieldFilter, as used by the list routes)")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_list_einvoice_configs(ctx, generalFields, fetch_all, extra_params):
    """List e-invoice configurations

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/eInvoiceConfigs/",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("create-einvoice-config", short_help="🔴 Create an e-invoice configuration")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_create_einvoice_config(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create an e-invoice configuration

    Body fields (--data JSON): fields (any), name (string), paymentMeans (any)

    Full schema: pland describe invoice create-einvoice-config

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/eInvoiceConfigs/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("get-einvoice-field-catalog")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_einvoice_field_catalog(ctx, fetch_all, extra_params):
    """List the fields an e-invoice configuration can set

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/eInvoiceConfigs/fieldCatalog",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("get-einvoice-mandatory-fields")
@click.option("--format", "format", required=True, type=click.Choice(["xrechnung", "zugferd"]), help="E-invoice format")
@click.option("--document-type", "--documentType", "documentType", required=True, type=click.Choice(["invoice", "correction", "selfBilling"]), help="Document type")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_einvoice_mandatory_fields(ctx, format, documentType, fetch_all, extra_params):
    """List the mandatory e-invoice fields for a format

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/eInvoiceConfigs/mandatoryFields",
        query={"format": format, "documentType": documentType}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("list-einvoice-field-sources")
@click.option("--bt", "bt", default=None, help="Business term (BT number) of the e-invoice field")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_list_einvoice_field_sources(ctx, bt, fetch_all, extra_params):
    """List where the value of an e-invoice field can come from

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/eInvoiceConfigs/sources",
        query={"bt": bt}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("get-einvoice-config")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_einvoice_config(ctx, id, extra_params):
    """Get an e-invoice configuration

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/eInvoiceConfigs/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("update-einvoice-config", short_help="🔴 Rename or change an e-invoice configuration")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_update_einvoice_config(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Rename or change an e-invoice configuration

    Body fields (--data JSON): fields (any), name (string)

    Full schema: pland describe invoice update-einvoice-config

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/invoices/eInvoiceConfigs/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("delete-einvoice-config", short_help="🔴 Delete an unused e-invoice configuration")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_delete_einvoice_config(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete an unused e-invoice configuration

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/invoices/eInvoiceConfigs/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable="Invoice", assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("copy-einvoice-config", short_help="🔴 Copy an e-invoice configuration")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_copy_einvoice_config(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Copy an e-invoice configuration

    Body fields (--data JSON): fields (any), name (string)

    Full schema: pland describe invoice copy-einvoice-config

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/eInvoiceConfigs/" + id + "/copy",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("calculate-letter-price")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_calculate_letter_price(ctx, data, dry_run, extra_params):
    """Calculate the cost of sending invoices as letters

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice calculate-letter-price

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/letterPrice",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("generate-combined-pdf")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_combined_pdf(ctx, data, output, dry_run, extra_params):
    """Generate one PDF that contains several invoices

    Body fields (--data JSON): fakturaDocumentIds (array), logToHistory (boolean)

    Full schema: pland describe invoice generate-combined-pdf

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/pdf",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("generate-preview")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_preview(ctx, data, output, dry_run, extra_params):
    """Render a draft invoice as a PDF preview

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/preview",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("send", short_help="🟡 Send invoices by email")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_send(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send invoices by email

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice send

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/send",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("send-async", short_help="🟡 Send invoices by email in the background")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_send_async(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send invoices by email in the background

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice send-async

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/sendAsync",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("send-letters", short_help="🟡 Send invoices as physical letters")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_send_letters(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send invoices as physical letters

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice send-letters

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/sendLetter",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("set-fixed-async", short_help="🟡 Finalize invoices in the background")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_set_fixed_async(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Finalize invoices in the background

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice set-fixed-async

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/setFixedAsync",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("archive-template", short_help="🟡 Archive an invoice template")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_archive_template(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Archive an invoice template

    Body fields (--data JSON): moveAssignmentsTo (string)

    Full schema: pland describe invoice archive-template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/templates/" + id + "/archive",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("copy-template", short_help="🟡 Copy an invoice template")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_copy_template(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Copy an invoice template

    Body fields (--data JSON): paymentMeans (any)

    Full schema: pland describe invoice copy-template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/templates/" + id + "/copy",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("check-template-einvoice", short_help="🟡 Check which records lack e-invoice values for an invoice template")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_check_template_einvoice(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Check which records lack e-invoice values for an invoice template

    Body fields (--data JSON): limit (integer), offset (integer)

    Full schema: pland describe invoice check-template-einvoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/templates/" + id + "/eInvoiceCheck",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("save-template-einvoice-check-value", short_help="🟡 Fill in a missing e-invoice value found by the template check")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_save_template_einvoice_check_value(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Fill in a missing e-invoice value found by the template check

    Body fields (--data JSON): entity (string), id (string), key (string), value (any)

    Full schema: pland describe invoice save-template-einvoice-check-value

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/templates/" + id + "/eInvoiceCheck/value",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("get-template-usage")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_template_usage(ctx, id, extra_params):
    """Show where an invoice template is used

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/templates/" + id + "/usage",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("generate-zip-async")
@click.option("--from", "from_", default=None, type=Timestamp(), help="Start of the time frame (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on any field (GeneralFieldFilter, as used by the list routes)")
@click.option("--mode", "mode", default=None, help="Export mode")
@click.option("--to", "to", default=None, type=Timestamp(upper=True), help="End of the time frame (epoch milliseconds) Accepts epoch ms, YYYY-MM-DD or ISO datetime (Europe/Berlin).")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_generate_zip_async(ctx, from_, generalFields, mode, to, data, dry_run, extra_params):
    """Export invoices as a ZIP archive in the background

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe invoice generate-zip-async

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/zipAsync",
        query={"from": from_, "generalFields": generalFields, "mode": mode, "to": to}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("add-documents-to")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_add_documents_to(ctx, id, data, dry_run, extra_params):
    """Add existing documents to an invoice

    Body fields (--data JSON): documentIdsToAdd (array)

    Full schema: pland describe invoice add-documents-to

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/addDocuments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("attach-documents-to")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_attach_documents_to(ctx, id, data, dry_run, extra_params):
    """Attach documents to an invoice

    Body fields (--data JSON): documentIdsToAttach (array)

    Full schema: pland describe invoice attach-documents-to

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/attachDocuments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("get-correction-draft")
@click.argument("ID")
@click.option("--full", "full", default=None, type=bool, help="Return the full draft")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_correction_draft(ctx, id, full, extra_params):
    """Get a draft correction for an invoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/" + id + "/correctionDraft",
        query={"full": full}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("create-correction", short_help="🔴 Create a correction for an invoice")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_create_correction(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Create a correction for an invoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/corrections",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="critical", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("get-missing-einvoice-values")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_missing_einvoice_values(ctx, id, extra_params):
    """List the values an invoice lacks for a valid e-invoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/" + id + "/eInvoiceMissingValues",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("recheck-einvoice", short_help="🟡 Re-run the e-invoice check of an invoice")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_recheck_einvoice(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Re-run the e-invoice check of an invoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/eInvoiceRecheck",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@invoice_group.command("download-einvoice-report")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_download_einvoice_report(ctx, id, extra_params):
    """Download the e-invoice validation report of an invoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/" + id + "/eInvoiceValidation/report",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@invoice_group.command("get-pdf-url")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_pdf_url(ctx, id, data, dry_run, extra_params):
    """Get a download URL for the PDF of an invoice

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/invoices/" + id + "/pdfUrl",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@invoice_group.command("get-referenced-faktura-documents")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_invoice_get_referenced_faktura_documents(ctx, id, extra_params):
    """Get referenced documents for invoice

    Source: inferred from the pland dashboard, verified 2026-08-15"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/invoices/" + id + "/referencedFakturaDocuments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

def register(root):
    root.add_command(invoice_group)
