"""Auto-generiert aus openapi.yaml — NICHT manuell editieren.
Regenerieren: python -m pland_cli._codegen.generate
"""
import click

from pland_cli._codegen.params import Sort, Timestamp  # noqa: F401
from pland_cli.aliases import ResourceGroup


@click.group("offers", cls=ResourceGroup, short_help="Offers (Angebote): create, PDF, send, accept or decline, link to assignments and invoices.")
def offers_group():
    """Offers (Angebote): create, PDF, send, accept or decline, link to assignments and invoices."""
    pass

@offers_group.command("list")
@click.option("--limit", "limit", default=None, type=int, help="Maximum number of items to return")
@click.option("--offset", "offset", default=None, type=int, help="Number of items to skip for pagination")
@click.option("--sort", "sort", default=None, type=Sort(), help="Sort order: field, -field (descending), field:asc|desc, or JSON {\"by\":\"<field>\",\"direction\":1}.")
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
@click.option("--offer-type-of", "--offerTypeOf", "offerTypeOf", default=None, help="Allowed: all, draft, open, overdue, accepted, declined, finished.")
@click.option("--assignment-ids", "--assignmentIds", "assignmentIds", default=None, help="")
@click.option("--activity-type-id", "--activityTypeId", "activityTypeId", default=None, help="")
@click.option("--general-field", "--generalField", "generalField", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_list(ctx, limit, offset, sort, status, name, ids, customer, objectIds, objectIdsByTag, statusTags, referenceIds, fakturaDocuments, issuedOnFrom, issuedOnTo, documentNumber, fakturaDocumentNames, documentPrefix, offerTypeOf, assignmentIds, activityTypeId, generalField, fetch_all, extra_params):
    """List offers

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/",
        query={"limit": limit, "offset": offset, "sort": sort, "status": status, "name": name, "ids": ids, "customer": customer, "objectIds": objectIds, "objectIdsByTag": objectIdsByTag, "statusTags": statusTags, "referenceIds": referenceIds, "fakturaDocuments": fakturaDocuments, "issuedOnFrom": issuedOnFrom, "issuedOnTo": issuedOnTo, "documentNumber": documentNumber, "fakturaDocumentNames": fakturaDocumentNames, "documentPrefix": documentPrefix, "offerTypeOf": offerTypeOf, "assignmentIds": assignmentIds, "activityTypeId": activityTypeId, "generalField": generalField}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("create")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_create(ctx, data, dry_run, extra_params):
    """Create offer

    Body fields (--data JSON): documentType (string, required), positions (array, required), customerId (string, required), referenceId (string, required), issuedOn (string, required), currency (string, required), address (AddressStruct, required), chatId (string), documentNumber (integer), useRappenrundung (boolean), objectId (string), statusTags (array), recipientId (string), ccRecipientIds (array), letterIds (array), numberPrefix (string), headerText (string), footerText (string), backgroundImageUrl (string), emailSubject (string), emailBody (string), attachedFakturaDocumentIds (array), attachedDocumentIds (array), languageCode (string), customer (Customer), … and 10 more

    Full schema: pland schema Offer

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("attach-documents-to")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_attach_documents_to(ctx, id, data, dry_run, extra_params):
    """Attach documents

    Body fields (--data JSON): dokumentIds (array)

    Full schema: pland describe offers attach-documents-to

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/attachDocuments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("add-documents-to")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_add_documents_to(ctx, id, data, dry_run, extra_params):
    """Add documents

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/addDocuments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("get-last-number")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get_last_number(ctx, fetch_all, extra_params):
    """Get last offer number

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/lastNumber",
        query={}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("list-referenced-faktura-documents-for")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_list_referenced_faktura_documents_for(ctx, id, extra_params):
    """List related documents

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/" + id + "/referencedFakturaDocuments",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("count")
@click.option("--status", "status", default=None, help="")
@click.option("--offer-type-of", "--offerTypeOf", "offerTypeOf", default=None, help="Allowed: all, draft, open, overdue, accepted, declined, finished.")
@click.option("--customer-id", "--customerId", "customerId", default=None, help="")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_count(ctx, status, offerTypeOf, customerId, fetch_all, extra_params):
    """Count offers

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/count",
        query={"status": status, "offerTypeOf": offerTypeOf, "customerId": customerId}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("get-distinct-values")
@click.option("--field-key", "--fieldKey", "fieldKey", required=True, help="Field name to get distinct values for")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get_distinct_values(ctx, fieldKey, fetch_all, extra_params):
    """Get distinct field values

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/distinctValues",
        query={"fieldKey": fieldKey}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("get")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get(ctx, id, extra_params):
    """Get offer by ID

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("delete", short_help="🟡 Delete offer")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_delete(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Delete offer

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='delete', path="/offers/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable="Offers", assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("update", short_help="🟡 Update offer")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_update(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Update offer

    Body fields (--data JSON): documentType (string, required), positions (array, required), customerId (string, required), referenceId (string, required), issuedOn (string, required), currency (string, required), address (AddressStruct, required), chatId (string), documentNumber (integer), useRappenrundung (boolean), objectId (string), statusTags (array), recipientId (string), ccRecipientIds (array), letterIds (array), numberPrefix (string), headerText (string), footerText (string), backgroundImageUrl (string), emailSubject (string), emailBody (string), attachedFakturaDocumentIds (array), attachedDocumentIds (array), languageCode (string), customer (Customer), … and 10 more

    Full schema: pland schema Offer

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='patch', path="/offers/" + id + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("get-or-create-chat")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get_or_create_chat(ctx, id, data, dry_run, extra_params):
    """Get/create offer chat

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/chat",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("create-preview")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_create_preview(ctx, data, output, dry_run, extra_params):
    """Create offer preview

    Body fields (--data JSON): documentType (string, required), positions (array, required), customerId (string, required), referenceId (string, required), issuedOn (string, required), currency (string, required), address (AddressStruct, required), chatId (string), documentNumber (integer), useRappenrundung (boolean), objectId (string), statusTags (array), recipientId (string), ccRecipientIds (array), letterIds (array), numberPrefix (string), headerText (string), footerText (string), backgroundImageUrl (string), emailSubject (string), emailBody (string), attachedFakturaDocumentIds (array), attachedDocumentIds (array), languageCode (string), customer (Customer), … and 10 more

    Full schema: pland schema Offer

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/preview",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("duplicate")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_duplicate(ctx, data, dry_run, extra_params):
    """Duplicate offers

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe offers duplicate

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/duplicate",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("generate-combined-pdf")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_generate_combined_pdf(ctx, data, output, dry_run, extra_params):
    """Generate combined offers PDF

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe offers generate-combined-pdf

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/pdf",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("generate-zip")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_generate_zip(ctx, data, output, dry_run, extra_params):
    """Generate offers ZIP

    Body fields (--data JSON): fakturaDocumentIds (array), from (string), to (string)

    Full schema: pland describe offers generate-zip

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/zip",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("send", short_help="🟡 Send offers")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_send(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send offers

    Body fields (--data JSON): fakturaDocumentIds (array, required), sendToEmail (string)

    Full schema: pland describe offers send

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/send",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("send-letters", short_help="🟡 Send offer letters")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_send_letters(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Send offer letters

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe offers send-letters

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/sendLetter",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("calculate-letter-price")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_calculate_letter_price(ctx, data, dry_run, extra_params):
    """Calculate letter price

    Body fields (--data JSON): fakturaDocumentIds (array), numberOfPages (integer)

    Full schema: pland describe offers calculate-letter-price

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/letterPrice",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("generate-pdf")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--output", type=click.Path(), help="Write the response to a file.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_generate_pdf(ctx, id, data, output, dry_run, extra_params):
    """Generate offer PDF

    Body fields (--data JSON): logToHistory (boolean), forceToCreate (boolean)

    Full schema: pland describe offers generate-pdf

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/pdf",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=output, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

@offers_group.command("set-fixed", short_help="🟡 Set offers to fixed/open")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_set_fixed(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Set offers to fixed/open

    Body fields (--data JSON): fakturaDocumentIds (array), fixedAtDate (string)

    Full schema: pland describe offers set-fixed

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/setFixed",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("set-to-accepted", short_help="🟡 Set offers to accepted")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_set_to_accepted(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Set offers to accepted

    Body fields (--data JSON): fakturaDocumentIds (array), acceptedOnDate (string)

    Full schema: pland describe offers set-to-accepted

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/setToAccepted",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("set-to-declined", short_help="🟡 Set offers to declined")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_set_to_declined(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Set offers to declined

    Body fields (--data JSON): fakturaDocumentIds (array), declinedOnDate (string)

    Full schema: pland describe offers set-to-declined

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/setToDeclined",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("generate-assignment-confirmations", short_help="🟡 Generate assignment confirmations")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_generate_assignment_confirmations(ctx, data, dry_run, assume_yes, confirm_token, extra_params):
    """Generate assignment confirmations

    Body fields (--data JSON): fakturaDocumentIds (array)

    Full schema: pland describe offers generate-assignment-confirmations

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/generateAssignmentConfirmations",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("link-to-assignment", short_help="🟡 Link offer to assignment")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_link_to_assignment(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Link offer to assignment

    Body fields (--data JSON): assignmentId (string)

    Full schema: pland describe offers link-to-assignment

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/createdAssignmentFromOffer",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("link-to-invoice", short_help="🟡 Link offer to invoice")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", "assume_yes", is_flag=True, help="Skip the confirmation (🟡 only; 🔴 needs a terminal or --confirm).")
@click.option("--confirm", "confirm_token", metavar="TOKEN", help="Pass the confirmation token instead of typing it at a terminal. For a caller without a TTY that has the user's explicit go; the token still has to match.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_link_to_invoice(ctx, id, data, dry_run, assume_yes, confirm_token, extra_params):
    """Link offer to invoice

    Body fields (--data JSON): invoiceId (string)

    Full schema: pland describe offers link-to-invoice

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/createdInvoiceFromOffer",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="confirm", draftable=None, assume_yes=assume_yes,
        confirm_token=confirm_token, has_body=True,
    )

@offers_group.command("get-partial-invoices-for")
@click.argument("ID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get_partial_invoices_for(ctx, id, extra_params):
    """Get partial invoices

    Source: documented by pland until 2026-11, still served"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/" + id + "/partialInvoices",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("list-templates")
@click.option("--general-fields", "--generalFields", "generalFields", default=None, help="Filter on any field (GeneralFieldFilter, as used by the list routes)")
@click.option("--all", "fetch_all", is_flag=True, help="Paginate through all pages.")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_list_templates(ctx, generalFields, fetch_all, extra_params):
    """List offer templates

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/templates/",
        query={"generalFields": generalFields}, extra_params=extra_params, fetch_all=fetch_all,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("get-template")
@click.argument("TEMPLATEID")
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get_template(ctx, templateid, extra_params):
    """Get an offer template

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='get', path="/offers/templates/" + templateid + "",
        query={}, extra_params=extra_params, fetch_all=False,
        data=None, file_=None, output=None, dry_run=False,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=False,
    )

@offers_group.command("get-pdf-url")
@click.argument("ID")
@click.option("--data", default=None, help="Request body as a JSON string.")
@click.option("--dry-run", "dry_run", is_flag=True, help="Show the request without sending it.")
@click.option("--yes", is_flag=True, hidden=True, expose_value=False)
@click.option("--confirm", metavar="TOKEN", hidden=True, expose_value=False)
@click.option("--extra-params", default=None, help="Additional query params as JSON.")
@click.pass_context
def _cmd_offers_get_pdf_url(ctx, id, data, dry_run, extra_params):
    """Get a download URL for the PDF of an offer

    Source: inferred from the pland dashboard, verified 2026-12-10"""
    from pland_cli._codegen.runtime import run_operation
    run_operation(
        ctx, method='post', path="/offers/" + id + "/pdfUrl",
        query={}, extra_params=extra_params, fetch_all=False,
        data=data, file_=None, output=None, dry_run=dry_run,
        risk="free", draftable=None, assume_yes=False,
        confirm_token=None, has_body=True,
    )

def register(root):
    root.add_command(offers_group)
