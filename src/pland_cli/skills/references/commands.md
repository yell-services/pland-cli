# pland — Command-Referenz (generiert)

## absences

Absences (Abwesenheiten): vacation and sick leave, approval, replacements, vacation entitlements, statistics.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland absences approve` | POST | Approve absence |
| `pland absences approve-many` | POST | Approve several absences at once |
| `pland absences assign-replacements` | POST | Assign absence replacements |
| `pland absences assign-single-replacement` | PATCH | Assign one replacement for a job affected by an absence |
| `pland absences assign-wrapper` | POST | Hand a tour of an absent employee to another employee |
| `pland absences can-we-notify-customers-about` | GET | Check whether customers can be notified about an absence |
| `pland absences cancel` | POST | Cancel absence |
| `pland absences count` | GET | Count absences |
| `pland absences count-new` | GET | Count new absences |
| `pland absences create` | POST | Create new absence |
| `pland absences create-for-multiple-users` | POST | Create the same absence for several employees |
| `pland absences create-holiday-claim` | POST | Add a vacation entitlement for an employee |
| `pland absences decline` | POST | Decline absence |
| `pland absences delete` | DELETE | Delete absence |
| `pland absences delete-holiday-claim` | DELETE | Delete a vacation entitlement |
| `pland absences delete-many` | POST | Delete several absences at once |
| `pland absences get` | GET | Get Absence |
| `pland absences get-capacities` | GET | Get staff capacity per day in a period |
| `pland absences get-statistics` | GET | Get absence statistics for a year |
| `pland absences get-statistics-employees` | GET | List employees with their absence statistics |
| `pland absences get-type-usage` | GET | Get how often each absence type is used |
| `pland absences get-user-days-absent` | GET | Get user days absent |
| `pland absences get-user-vacation-days` | GET | Get user vacation days |
| `pland absences list` | GET | List Absence |
| `pland absences list-holiday-claims` | GET | List vacation entitlements of employees |
| `pland absences list-personal` | GET | List personal absences |
| `pland absences preview-days` | POST | Preview how many days an absence would take for an employee |
| `pland absences preview-days-for-multiple-users` | POST | Preview the absence day count for several employees |
| `pland absences recalculate-paid-time` | POST | Recalculate the paid time of an absence |
| `pland absences refresh-statistics` | POST | Recompute the absence statistics |
| `pland absences update` | PATCH | Update absence |
| `pland absences update-holiday-claim` | PATCH | Update a vacation entitlement |

## activity-types

Activity types (Tätigkeiten): categories of work assigned to jobs.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland activity-types create` | POST | Create activity type |
| `pland activity-types delete` | DELETE | Delete activity type |
| `pland activity-types get` | GET | Get activity type |
| `pland activity-types list` | GET | List activity types |
| `pland activity-types update` | PATCH | Update activity type |

## api-keys

API keys of the company: list, create, rotate, expire.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland api-keys create-api-key` | POST | Create API Key |
| `pland api-keys delete-api-key` | DELETE | Expire API Key |
| `pland api-keys get-api-key` | GET | List API Keys |
| `pland api-keys update-api-key` | PATCH | Rotate API Key |

## articles

Articles (Artikel, Material): stock, default articles per budget, material for objects.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland articles become-default` | POST | Set article as default for a budget |
| `pland articles create-custom` | POST | Create a new article (custom logic) |
| `pland articles delete` | DELETE | Delete article |
| `pland articles get` | GET | Get article by ID |
| `pland articles get-distinct-values-custom` | GET | Get distinct values for articles (custom) |
| `pland articles get-last-number` | GET | Get last article number |
| `pland articles is-default` | GET | Check if article is default |
| `pland articles list` | GET | List all articles |
| `pland articles list-objects-for` | GET | List objects for an article |
| `pland articles order-material` | POST | Order material for an object |
| `pland articles remove-as-default` | POST | Remove the default flag from several articles |
| `pland articles remove-default` | DELETE | Remove article as default |
| `pland articles set-as-default` | POST | Set several articles as default articles for a budget |
| `pland articles update` | PATCH | Update article |
| `pland articles update-amount-in-stock` | PATCH | Update amount in stock for multiple articles |

## assets

Secure, time-limited URL for a stored file (asset).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland assets redirect-to-secure` | GET | Get secure asset URL |

## assignment-confirmations

Assignment confirmations (Auftragsbestätigungen): create, PDF, send by email or letter.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland assignment-confirmations add-documents-to` | POST | Add new documents |
| `pland assignment-confirmations attach-documents-to` | POST | Attach documents |
| `pland assignment-confirmations calculate-letter-price` | POST | Calculate the cost of sending assignment confirmations as letters |
| `pland assignment-confirmations create-preview` | POST | Create assignment confirmation preview |
| `pland assignment-confirmations delete` | DELETE | Delete assignment confirmation |
| `pland assignment-confirmations generate-combined-pdf` | POST | Generate combined PDF |
| `pland assignment-confirmations generate-single-pdf` | POST | Generate PDF for assignment confirmation |
| `pland assignment-confirmations get` | GET | Get assignment confirmation by ID |
| `pland assignment-confirmations get-pdf-url` | POST | Get a download URL for the PDF of an assignment confirmation |
| `pland assignment-confirmations list-referenced-documents` | GET | List referenced documents |
| `pland assignment-confirmations send` | POST | Send assignment confirmations |
| `pland assignment-confirmations send-letters` | POST | Send assignment confirmations as physical letters |

## assignments

Assignments (Aufträge): customer orders with their jobs, prices, recurring invoices and costs.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland assignments calculate-capacities` | POST | Calculate assignment capacities |
| `pland assignments calculate-covers` | POST | Calculate assignment coverage |
| `pland assignments count-with-filter` | GET | Count assignments with filter |
| `pland assignments create` | POST | Create an assignment |
| `pland assignments create-invoices-for` | POST | Create invoices for assignments |
| `pland assignments create-service-reports-for` | POST | Create service reports for assignments |
| `pland assignments delete` | DELETE | Delete assignment |
| `pland assignments duplicate` | POST | Duplicate assignments |
| `pland assignments generate-recurring-invoices` | POST | Generate recurring invoices (Debug) |
| `pland assignments get-cost-details` | POST | Get the cost breakdown of one assignment |
| `pland assignments get-costs` | POST | Get cost figures of assignments in a time frame |
| `pland assignments get-distinct-field-values` | GET | Get distinct field values |
| `pland assignments get-last-number` | GET | Get last assignment number |
| `pland assignments get-next-invoice-date-preview` | POST | Preview next invoice dates |
| `pland assignments get-or-create-chat` | POST | Get or create assignment chat |
| `pland assignments get-partial-invoices-for` | GET | Get partial invoices for assignment |
| `pland assignments get-user` | GET | Get user assignments |
| `pland assignments list` | GET | List assignments |
| `pland assignments realize-dynamic-positions` | POST | Realize dynamic positions |
| `pland assignments recheck-einvoice-preview` | POST | Check an assignment's invoice data against the e-invoice rules |
| `pland assignments set-end-date` | POST | Set assignment and jobs end date |
| `pland assignments update` | PATCH | Update assignment |
| `pland assignments update-many` | PATCH | Update multiple assignments |
| `pland assignments update-product-prices` | PATCH | Update product prices |
| `pland assignments view` | GET | Get assignment by ID |

## assistant

Paula, the AI chat assistant: chats, messages, approvals, seats, WhatsApp link.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland assistant add-seats` | POST | Give users a Paula assistant seat (books licences) |
| `pland assistant cancel-conversation` | POST | Stop what Paula is currently doing in a chat |
| `pland assistant confirm-compliance` | POST | Confirm the Paula assistant's compliance notice |
| `pland assistant create-conversation` | POST | Start a new chat with the Paula assistant |
| `pland assistant create-whatsapp-link` | POST | Create a link that connects WhatsApp with Paula |
| `pland assistant disconnect-whatsapp` | DELETE | Disconnect WhatsApp from the Paula assistant |
| `pland assistant get-conversation` | GET | Get a chat with the Paula assistant |
| `pland assistant get-quota` | GET | Show the Paula assistant's usage quota |
| `pland assistant get-seat-usage-history` | GET | Show Paula assistant usage per seat over a period |
| `pland assistant get-whatsapp-status` | GET | Show whether WhatsApp is connected to Paula |
| `pland assistant list-conversation-messages` | GET | List the messages of a Paula assistant chat |
| `pland assistant list-conversations` | GET | List the current user's chats with the Paula assistant |
| `pland assistant list-seat-usage-conversations` | GET | List the chats behind the Paula assistant usage |
| `pland assistant list-seats` | GET | List the Paula assistant seats and their users |
| `pland assistant list-suggestions` | GET | List the prompt suggestions for a new Paula chat |
| `pland assistant remove-seat` | DELETE | Remove a Paula assistant seat |
| `pland assistant request-seat` | POST | Ask the admins for a Paula assistant seat |
| `pland assistant request-tokens` | POST | Ask for more Paula tokens when the quota runs out |
| `pland assistant send-message` | POST | Send a message to Paula in a chat |
| `pland assistant submit-approval` | POST | Approve or reject an action Paula proposed in a chat |
| `pland assistant submit-message-feedback` | POST | Rate one of Paula's answers |
| `pland assistant submit-question-answer` | POST | Answer a question Paula asked in a chat |
| `pland assistant transcribe-voice` | POST | Transcribe a voice recording for a Paula chat |
| `pland assistant transcribe-voice-stream` | POST | Transcribe a voice recording as a stream |
| `pland assistant update-auto-approved-types` | POST | Turn auto-approval of a Paula action type on or off |
| `pland assistant update-conversation-connections` | PATCH | Set which Paula connectors are active in a chat |

## authentication

Login, SMS codes and password reset or change of a pland user.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland authentication create-auth-using-sms` | POST | SMS Authentication |
| `pland authentication create-change-password` | POST | Change Password |
| `pland authentication create-login` | POST | User Login |
| `pland authentication create-password` | POST | Reset Password Request |
| `pland authentication create-request-auth-code` | POST | Request SMS Authentication Code |
| `pland authentication create-set` | POST | Set New Password with Token |

## banking

Bank connections via finAPI (Bankanbindung): link accounts, refresh, import transactions.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland banking connect-bank` | POST | Start linking a bank account |
| `pland banking delete-all-integrations` | GET | Remove all bank connections of the company |
| `pland banking disconnect-bank-connection` | DELETE | Remove a bank connection |
| `pland banking list-bank-connections` | GET | List bank connections |
| `pland banking start-background-update` | GET | Start a background refresh of all bank connections |
| `pland banking sync-bank-connection-accounts` | POST | Refresh the accounts of a bank connection from the bank |
| `pland banking sync-fin-api-transactions` | GET | Import new bank transactions from finAPI |
| `pland banking update-bank-connection-accounts` | PATCH | Update the accounts of a bank connection |

## banking-transactions

Bank transactions (Kontoumsätze): list, match to invoices, ignore, senders.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland banking-transactions create` | POST | Create banking transaction |
| `pland banking-transactions delete` | DELETE | Delete banking transaction |
| `pland banking-transactions delete-many` | POST | Delete multiple transactions |
| `pland banking-transactions get-distinct-values` | GET | Get distinct values |
| `pland banking-transactions get-matching-invoices` | GET | Get matching invoices for transaction |
| `pland banking-transactions ignore` | POST | Ignore/unignore transactions |
| `pland banking-transactions list` | GET | List banking transactions |
| `pland banking-transactions list-senders` | GET | List transaction senders |
| `pland banking-transactions match-to-invoices` | POST | Match transaction to invoices |
| `pland banking-transactions unmatch` | POST | Unmatch transaction from invoices |

## billing

The company's own pland subscription: plans, payment methods, Paula usage, checkout.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland billing checkout-erp-upgrade` | POST | Start the checkout to book the ERP upgrade (paid) |
| `pland billing checkout-paula-plan` | POST | Start the checkout to book a Paula plan (paid) |
| `pland billing create-portal-session` | POST | Open a session in the pland subscription's billing portal |
| `pland billing get-usage` | GET | Show the company's Paula usage in the billing cycle |
| `pland billing list-payment-methods` | GET | List the payment methods of the pland subscription |
| `pland billing list-plans` | GET | List the bookable pland plans and the active ones |
| `pland billing refresh-plans` | POST | Reload the company's pland plans from the billing system |
| `pland billing set-paula-overage-limit` | PATCH | Set how much Paula usage beyond the plan is allowed (paid) |
| `pland billing track-plan-interest` | POST | Record interest in a pland plan (tracking only) |

## building-keys

Building keys (Schlüsselverwaltung) held for customer objects, and who holds each key.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland building-keys create` | POST | Create a building key |
| `pland building-keys delete` | DELETE | Delete a building key |
| `pland building-keys get` | GET | Get a building key |
| `pland building-keys get-last-number` | GET | Get the highest building key number |
| `pland building-keys list` | GET | List building keys |
| `pland building-keys update` | PATCH | Update a building key |

## calls

Phone calls Paula, the AI phone assistant, answered: list, read state, rating.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland calls count-new` | GET | Count unread Paula calls |
| `pland calls delete` | DELETE | Delete a phone call answered by Paula |
| `pland calls get` | GET | Get a phone call answered by Paula |
| `pland calls list` | GET | List the phone calls answered by Paula |
| `pland calls mark-all-as-read` | POST | Mark all Paula calls as read or unread |
| `pland calls mark-as-read` | POST | Mark Paula calls as read or unread |
| `pland calls rerate` | POST | Re-run the AI rating of the company's Paula calls |
| `pland calls submit-user-feedback` | POST | Rate how Paula handled a call |
| `pland calls update-contact` | POST | Change the contact a Paula call belongs to |

## chat-legacy

Old Stream chat channels: token, create, members, invite SMS; messages are in logbuch.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland chat-legacy add-channel-members` | POST | Add channel members |
| `pland chat-legacy create-channel` | POST | Create chat channel |
| `pland chat-legacy get-user-token` | GET | Get chat user token |
| `pland chat-legacy remove-channel-members` | POST | Remove channel members |
| `pland chat-legacy send-invite-sms` | POST | Send chat invite SMS |
| `pland chat-legacy update-channel` | POST | Update chat channel |

## client

Public customer portal routes (Kundenportal): accept offers, complaints, shared forms, signatures.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland client accept-offer` | GET | Accept offer |
| `pland client create-unauthorized-complain` | POST | Create complaint |
| `pland client create-unauthorized-task` | POST | Create task |
| `pland client decline-offer` | GET | Decline offer |
| `pland client get-company-info-unauthorized` | GET | Get company info |
| `pland client get-credit` | GET | Get credit document |
| `pland client get-form` | GET | Get a shared form by its public link token |
| `pland client get-form-template` | GET | Get a form template for public filling by a customer |
| `pland client get-invoice` | GET | Get invoice document |
| `pland client get-object-documentation` | GET | Get object documentation |
| `pland client get-offer` | GET | Get offer document |
| `pland client get-sign-request` | GET | Get a signature request by its public link token |
| `pland client get-task-types` | GET | List task types offered on the public customer request form |
| `pland client list-form-templates` | GET | List form templates a customer can fill for an object |
| `pland client preview-form` | POST | Preview a publicly shared form with the given answers |
| `pland client start-form` | POST | Start a new form from a template via the public link |
| `pland client submit-form` | POST | Submit a publicly shared form |
| `pland client submit-signature` | POST | Sign a form document via the public signature link |
| `pland client upload-documents` | POST | Upload documents |
| `pland client upload-form-documents` | POST | Upload documents to a shared form |
| `pland client upload-signature` | POST | Upload a signature image via the public signature link |
| `pland client upload-to-complaint` | POST | Upload complaint image |

## company

Company data (Firmendaten), logo, email settings and number ranges (Nummernkreise).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland company accept-number-range-suggestion` | POST | Accept the suggested format of a number range |
| `pland company consent-to-bank-integration` | POST | Consent to bank integration |
| `pland company decline-number-range-suggestion` | POST | Decline the suggested format of a number range |
| `pland company disable-custom-email-settings` | POST | Disable custom email settings |
| `pland company discard-scheduled-number-range` | DELETE | Discard the scheduled change of a number range |
| `pland company get-info` | GET | Get company information |
| `pland company list-number-ranges` | GET | List the company's number ranges |
| `pland company preview-number-range` | POST | Preview the numbers a number range format produces |
| `pland company save-active-number-range` | PUT | Change the active format of a number range |
| `pland company save-scheduled-number-range` | PUT | Schedule a change of a number range |
| `pland company set-custom-email-settings` | POST | Set custom email settings |
| `pland company set-info` | PATCH | Set company info |
| `pland company set-logo` | POST | Set company logo |

## contacts

Contacts (Ansprechpartner) of customers, objects and jobs, and contact groups.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland contacts create` | POST | Create contact |
| `pland contacts create-group` | POST | Create a contact group |
| `pland contacts delete` | DELETE | Delete contact |
| `pland contacts get` | GET | Get contact |
| `pland contacts get-distinct-values` | GET | Get distinct values |
| `pland contacts get-group` | GET | Get a contact group |
| `pland contacts list` | GET | List contacts |
| `pland contacts list-for-object` | GET | List contacts for object |
| `pland contacts list-job` | GET | List job contacts |
| `pland contacts update` | PATCH | Update contact |
| `pland contacts update-many` | PATCH | Batch update contacts |

## credit

Credit notes (Gutschriften): create, PDF, XRechnung and ZUGFeRD, send.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland credit add-documents-to` | POST | Add documents to credit note |
| `pland credit attach-documents-to` | POST | Attach documents to credit note |
| `pland credit calculate-letter-price` | POST | Calculate the cost of sending credit notes as letters |
| `pland credit create` | POST | Create credit note |
| `pland credit create-preview` | POST | Create credit note preview |
| `pland credit delete` | DELETE | Delete credit note |
| `pland credit download-einvoice-report` | GET | Download the e-invoice validation report of a credit note |
| `pland credit duplicate` | POST | Duplicate credit note |
| `pland credit generate-combined-pdf` | POST | Generate combined credit PDF |
| `pland credit generate-pdf` | POST | Generate credit note PDF |
| `pland credit generate-xinvoice` | POST | Generate XRechnung XML for credit notes |
| `pland credit generate-zip` | POST | Generate credit ZIP archive |
| `pland credit generate-zugferd-pdf` | POST | Generate ZUGFeRD PDFs for credit notes |
| `pland credit get` | GET | Get credit note |
| `pland credit get-count` | GET | Get credit count |
| `pland credit get-distinct-values` | GET | Get distinct field values |
| `pland credit get-last-number` | GET | Get last credit number |
| `pland credit get-or-create-chat` | POST | Get or create credit note chat |
| `pland credit get-pdf-url` | POST | Get a download URL for the PDF of a credit note |
| `pland credit list` | GET | List credit notes |
| `pland credit list-referenced-faktura-documents-from` | GET | List referenced faktura documents |
| `pland credit send` | POST | Send credit notes |
| `pland credit send-letters` | POST | Send credit notes as physical letters |
| `pland credit send-with-xrechnung` | POST | Send credit notes by email with XRechnung attachments |
| `pland credit send-with-zugferd` | POST | Send credit notes by email as ZUGFeRD PDFs |
| `pland credit set-fixed` | POST | Set credit notes to fixed |
| `pland credit update` | PATCH | Update credit note |

## custom-fields

Custom field definitions (Zusatzfelder) for records.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland custom-fields count` | GET | Count custom field definitions |
| `pland custom-fields create` | POST | Create a custom field |
| `pland custom-fields delete` | DELETE | Delete a custom field |
| `pland custom-fields get` | GET | Get a custom field |
| `pland custom-fields get-distinct-values` | GET | Distinct values for a custom field |
| `pland custom-fields list` | GET | List custom field definitions |

## customer-objects

Customer objects (Objekte; API path objects): the sites served, with material, managers, tags.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland customer-objects add-material` | POST | Add material to object |
| `pland customer-objects change-material-budget` | PATCH | Change material budget |
| `pland customer-objects count` | GET | Count customer objects |
| `pland customer-objects create` | POST | Create customer object |
| `pland customer-objects delete` | DELETE | Delete customer object |
| `pland customer-objects ensure-location` | POST | Geocode a customer object if needed |
| `pland customer-objects get` | GET | Get customer object by ID |
| `pland customer-objects get-assigned-managers` | GET | Get assigned object managers |
| `pland customer-objects get-available-tags` | GET | Get available object tags |
| `pland customer-objects get-basic-assignments-of` | GET | Get object assignments for time tracking |
| `pland customer-objects get-by-number` | GET | Get customer object by number |
| `pland customer-objects get-distinct-values` | GET | Distinct values for a customer object field |
| `pland customer-objects get-last-number` | GET | Get last object number |
| `pland customer-objects list` | GET | List customer objects |
| `pland customer-objects list-active-users-on` | GET | List active users on object |
| `pland customer-objects list-by` | GET | List objects by customer |
| `pland customer-objects list-by-location` | GET | List customer objects by location |
| `pland customer-objects list-material` | GET | List object material |
| `pland customer-objects remove-article-from-all` | POST | Remove an article from the material lists of customer objects |
| `pland customer-objects remove-material` | DELETE | Remove material from object |
| `pland customer-objects set-end-date-for-and-assignments` | POST | Set end date for object and assignments |
| `pland customer-objects set-location` | POST | Set object location |
| `pland customer-objects update` | PATCH | Update customer object |

## customers

Customers (Kunden): master data, end date, documentation.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland customers count` | GET | Count customers |
| `pland customers create` | POST | Create customer |
| `pland customers delete` | DELETE | Delete customer |
| `pland customers get` | GET | Get customer |
| `pland customers get-distinct-values` | GET | Get distinct values |
| `pland customers get-documentation` | GET | Get customer documentation |
| `pland customers get-last-number` | GET | Get last customer number |
| `pland customers get-or-create-chat` | POST | Get/create customer chat |
| `pland customers list` | GET | List customers |
| `pland customers set-end-date` | POST | Set customer end date |
| `pland customers update` | PATCH | Update customer |
| `pland customers update-many` | PATCH | Batch update customers |

## demo

pland demo companies and sample data; writes sample records into the company.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland demo activate-data` | POST | Fill the current company with pland's demo data |
| `pland demo create-company` | POST | Create a pland demo company |

## documents

Documents (Dokumente) of records: upload, search, tags, automatic analysis.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland documents analyze` | POST | Analyze a document automatically |
| `pland documents copy-chat-attachment-to` | POST | Save a chat attachment as a document of a record |
| `pland documents create` | POST | Upload document(s) |
| `pland documents create-with-url` | POST | Create document from URL |
| `pland documents delete` | DELETE | Delete document |
| `pland documents exists` | GET | Check document existence |
| `pland documents get` | GET | Get document by ID |
| `pland documents get-for-entity` | GET | Get documents for an entity |
| `pland documents get-tags` | GET | Get document tags |
| `pland documents list-by-ids` | GET | List documents by IDs |
| `pland documents search` | GET | Search documents by text |
| `pland documents update` | PATCH | Update document |

## email-accounts

Connected email accounts: connect, signatures, writing style, sharing.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland email-accounts connect` | POST | Start connecting a new email account |
| `pland email-accounts delete` | DELETE | Disconnect an email account |
| `pland email-accounts delete-signature` | DELETE | Delete a signature of an email account |
| `pland email-accounts generate-style` | POST | Regenerate the writing style of an email account |
| `pland email-accounts get` | GET | List connected email accounts |
| `pland email-accounts retrigger-signature` | POST | Re-extract the email signature of an account |
| `pland email-accounts update-settings` | PUT | Update sharing and Paula settings of an email account |
| `pland email-accounts update-signature` | PUT | Create or update a signature of an email account |
| `pland email-accounts update-signature-default` | PUT | Set the default signature of an email account for users |
| `pland email-accounts update-style` | PATCH | Update the writing style guide of an email account |

## emails

Emails of connected mailboxes: read, threads, send, reply, Paula drafts, attachments.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland emails count-new` | GET | Count new emails |
| `pland emails delete` | DELETE | Delete an email |
| `pland emails delete-many` | POST | Delete several emails |
| `pland emails download-attachment` | GET | Download an email attachment |
| `pland emails generate-draft` | POST | Generate an email draft with Paula |
| `pland emails get` | GET | Get an email |
| `pland emails get-folder-counts` | GET | Get email counts per folder |
| `pland emails get-inline-attachment` | GET | Get an inline image of an email |
| `pland emails get-remote-image` | GET | Load a remote image of an email through the server |
| `pland emails get-threads` | GET | List email threads |
| `pland emails link-attachment` | POST | Link an email attachment to a record |
| `pland emails list` | GET | List emails |
| `pland emails mark-as-read` | PATCH | Mark an email as read or unread |
| `pland emails permanently-delete` | DELETE | Delete an email permanently |
| `pland emails restore` | POST | Restore a deleted email |
| `pland emails send-new` | POST | Send a new email |
| `pland emails send-reply` | POST | Send a reply to an email |
| `pland emails set-archived` | PATCH | Archive or unarchive an email |
| `pland emails set-important` | PATCH | Mark an email as important or not |
| `pland emails sync-draft-to-mailbox` | POST | Copy an email draft to the mailbox |
| `pland emails trigger-sync` | POST | Sync the mailboxes now |
| `pland emails update-contact` | POST | Assign the sender of an email to a contact |
| `pland emails update-many` | PATCH | Update several emails at once |

## entity-memory

Rules Paula remembers per entity type.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland entity-memory create-rule` | POST | Add a remembered rule for the assistant |
| `pland entity-memory delete-rule` | DELETE | Delete a remembered assistant rule |
| `pland entity-memory list-rules` | GET | List the assistant's remembered rules for an entity type |
| `pland entity-memory update-rule` | PATCH | Change the text of a remembered assistant rule |

## equipment

Equipment (Geräte, Maschinen): master data and chat.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland equipment create` | POST | Create equipment |
| `pland equipment delete` | DELETE | Delete equipment |
| `pland equipment get` | GET | Get equipment |
| `pland equipment get-distinct-values` | GET | Get distinct values |
| `pland equipment get-or-create-chat` | POST | Get/create equipment chat |
| `pland equipment list` | GET | List equipment |
| `pland equipment update` | PATCH | Update equipment |
| `pland equipment update-many` | PATCH | Batch update equipment |

## equipment-types

Equipment types (Gerätetypen).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland equipment-types create` | POST | Create equipment type |
| `pland equipment-types delete` | DELETE | Delete equipment type |
| `pland equipment-types get` | GET | Get equipment type |
| `pland equipment-types get-distinct-values` | GET | Get distinct values |
| `pland equipment-types list` | GET | List equipment types |
| `pland equipment-types update` | PATCH | Update equipment type |

## export-configs

Payroll export configurations (e.g. DATEV Lohn): how salary data is exported.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland export-configs create` | POST | Create a payroll export configuration |
| `pland export-configs delete` | DELETE | Delete a payroll export configuration |
| `pland export-configs get` | GET | Get a payroll export configuration |
| `pland export-configs list` | GET | List payroll export configurations |
| `pland export-configs update` | PATCH | Update a payroll export configuration |

## exports

Background exports (Exportliste), e.g. invoice ZIPs and payroll exports: state, accept, cancel.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland exports accept` | POST | Accept an export |
| `pland exports cancel` | POST | Cancel a running export |
| `pland exports delete` | DELETE | Delete an export |
| `pland exports get` | GET | Get an export |
| `pland exports list` | GET | List exports |

## forms

Forms and form templates (Formulare, Checklisten): fill, sign, share, PDF.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland forms apply-prefill-deviation` | POST | Apply a changed prefilled value of a form to its source record |
| `pland forms change-signature-address` | POST | Change the email address of a form signer |
| `pland forms copy-system-template` | POST | Copy a ready-made form template |
| `pland forms create-from-template` | POST | Create a form from a form template |
| `pland forms create-template` | POST | Create a form template |
| `pland forms delete` | DELETE | Delete a form |
| `pland forms delete-many` | POST | Delete several forms |
| `pland forms delete-many-templates` | POST | Delete several form templates |
| `pland forms delete-template` | DELETE | Delete a form template |
| `pland forms duplicate-template` | POST | Duplicate a form template |
| `pland forms generate-from-template` | POST | Generate forms from a form template |
| `pland forms generate-pdf` | POST | Generate the PDF of a form |
| `pland forms get` | GET | Get a form |
| `pland forms get-fill-link` | GET | Get the link for filling a form |
| `pland forms get-signature-link` | GET | Get the signature link of a form signer |
| `pland forms get-template` | GET | Get a form template |
| `pland forms get-template-legacy-pdf-blocks` | GET | Convert a legacy PDF layout of a form template |
| `pland forms list` | GET | List forms |
| `pland forms list-system-templates` | GET | List pland's ready-made form templates |
| `pland forms list-templates` | GET | List form templates |
| `pland forms resend-signature` | POST | Resend a signature request |
| `pland forms revoke-share-link` | DELETE | Revoke the share link of a form |
| `pland forms revoke-signature` | POST | Revoke a signature request |
| `pland forms save-answers` | POST | Save the answers of a form |
| `pland forms send-pdf-by-email` | POST | Email the PDF of a form |
| `pland forms send-share-link-by-email` | POST | Email the share link of a form |
| `pland forms sign-in-person` | POST | Sign a form in person |
| `pland forms unprocess` | POST | Reopen a processed form |
| `pland forms update` | PATCH | Update a form |
| `pland forms update-signer` | PATCH | Update a form signer |
| `pland forms update-status` | POST | Change the status of a form |
| `pland forms update-template` | PATCH | Update a form template |

## history

Change history of an invoicing document (invoice, credit note, offer).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland history get-faktura-document` | GET | Get the history of an invoicing document |

## holiday

Public holidays (Feiertage): list, import, edit.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland holiday create` | POST | Create holiday |
| `pland holiday delete` | DELETE | Delete holiday |
| `pland holiday import` | POST | Import holidays |
| `pland holiday list` | GET | List holidays |
| `pland holiday update` | PATCH | Update holiday |

## implementation

Onboarding progress (Einführung) of all users: invited, logged in, assigned to jobs.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland implementation get-progress` | GET | Get user implementation progress |

## invoice

Invoices (Rechnungen): create, finalize, PDF, send, cancel, e-invoice (XRechnung, ZUGFeRD) configurations.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland invoice add-documents-to` | POST | Add existing documents to an invoice |
| `pland invoice archive-template` | POST | Archive an invoice template |
| `pland invoice attach-documents-to` | POST | Attach documents to an invoice |
| `pland invoice calculate-letter-price` | POST | Calculate the cost of sending invoices as letters |
| `pland invoice check-template-einvoice` | POST | Check which records lack e-invoice values for an invoice template |
| `pland invoice copy-einvoice-config` | POST | Copy an e-invoice configuration |
| `pland invoice copy-template` | POST | Copy an invoice template |
| `pland invoice count` | GET | Count invoices |
| `pland invoice create` | POST | Create invoice |
| `pland invoice create-correction` | POST | Create a correction for an invoice |
| `pland invoice create-einvoice-config` | POST | Create an e-invoice configuration |
| `pland invoice delete` | DELETE | Delete invoice |
| `pland invoice delete-einvoice-config` | DELETE | Delete an unused e-invoice configuration |
| `pland invoice delete-many` | POST | Delete several invoices |
| `pland invoice download-einvoice-report` | GET | Download the e-invoice validation report of an invoice |
| `pland invoice duplicate` | POST | Duplicate several invoices |
| `pland invoice export` | POST | Export invoices |
| `pland invoice generate-combined-pdf` | POST | Generate one PDF that contains several invoices |
| `pland invoice generate-multiple-zugferd-pdfs` | POST | Generate ZUGFeRD PDFs for multiple invoices |
| `pland invoice generate-preview` | POST | Render a draft invoice as a PDF preview |
| `pland invoice generate-remaining-payments` | POST | Generate remaining payments for invoices |
| `pland invoice generate-single-zugferd-pdf` | POST | Generate ZUGFeRD PDF for invoice |
| `pland invoice generate-xinvoice-xml` | POST | Generate XRechnung XML for invoice |
| `pland invoice generate-zip-async` | POST | Export invoices as a ZIP archive in the background |
| `pland invoice get` | GET | Get invoice by ID |
| `pland invoice get-correction-draft` | GET | Get a draft correction for an invoice |
| `pland invoice get-dashboard-data` | POST | Get invoice dashboard data |
| `pland invoice get-distinct-values` | GET | Get distinct field values |
| `pland invoice get-einvoice-config` | GET | Get an e-invoice configuration |
| `pland invoice get-einvoice-field-catalog` | GET | List the fields an e-invoice configuration can set |
| `pland invoice get-einvoice-mandatory-fields` | GET | List the mandatory e-invoice fields for a format |
| `pland invoice get-last-number` | GET | Get last invoice number |
| `pland invoice get-missing-einvoice-values` | GET | List the values an invoice lacks for a valid e-invoice |
| `pland invoice get-pdf-url` | POST | Get a download URL for the PDF of an invoice |
| `pland invoice get-referenced-faktura-documents` | GET | Get referenced documents for invoice |
| `pland invoice get-template-usage` | GET | Show where an invoice template is used |
| `pland invoice get-transactions` | GET | Get matching transactions for invoice |
| `pland invoice link-to-credit` | POST | Link invoice to credit |
| `pland invoice link-to-reminder` | POST | Link invoice to reminder |
| `pland invoice list` | GET | List invoices |
| `pland invoice list-einvoice-configs` | GET | List e-invoice configurations |
| `pland invoice list-einvoice-field-sources` | GET | List where the value of an e-invoice field can come from |
| `pland invoice recheck-einvoice` | POST | Re-run the e-invoice check of an invoice |
| `pland invoice save-template-einvoice-check-value` | POST | Fill in a missing e-invoice value found by the template check |
| `pland invoice send` | POST | Send invoices by email |
| `pland invoice send-async` | POST | Send invoices by email in the background |
| `pland invoice send-letters` | POST | Send invoices as physical letters |
| `pland invoice send-with-xrechnung` | POST | Send invoices with XRechnung attachments |
| `pland invoice send-with-zugferd` | POST | Send invoices with ZUGFeRD attachments |
| `pland invoice set-canceled` | POST | Cancel invoices |
| `pland invoice set-fixed` | POST | Set invoices to fixed status |
| `pland invoice set-fixed-async` | POST | Finalize invoices in the background |
| `pland invoice update` | PATCH | Update invoice |
| `pland invoice update-einvoice-config` | PATCH | Rename or change an e-invoice configuration |

## invoice-reminder-templates

Templates for payment reminders (Mahnvorlagen).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland invoice-reminder-templates create` | POST | Create invoice reminder template |
| `pland invoice-reminder-templates delete` | DELETE | Delete invoice reminder template |
| `pland invoice-reminder-templates get` | GET | Get invoice reminder template |
| `pland invoice-reminder-templates get-distinct-values` | GET | Get distinct field values |
| `pland invoice-reminder-templates list` | GET | List invoice reminder templates |
| `pland invoice-reminder-templates update` | PATCH | Update invoice reminder template |

## invoice-reminders

Payment reminders (Mahnungen): create from invoices, PDF, send.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland invoice-reminders add-documents-to` | POST | Add documents to reminder |
| `pland invoice-reminders attach-documents-to` | POST | Attach documents to reminder |
| `pland invoice-reminders calculate-letter-price` | POST | Calculate the cost of sending invoice reminders as letters |
| `pland invoice-reminders create` | POST | Create invoice reminder |
| `pland invoice-reminders create-from` | POST | Create reminders from invoices |
| `pland invoice-reminders create-preview` | POST | Create reminder preview |
| `pland invoice-reminders delete` | DELETE | Delete invoice reminder |
| `pland invoice-reminders generate-combined-pdf` | POST | Generate combined PDF for reminders |
| `pland invoice-reminders generate-pdf` | POST | Generate reminder PDF |
| `pland invoice-reminders get` | GET | Get invoice reminder |
| `pland invoice-reminders get-distinct-values` | GET | Get distinct field values for invoice reminders |
| `pland invoice-reminders get-or-create-chat` | POST | Get or create reminder chat |
| `pland invoice-reminders get-pdf-url` | POST | Get a download URL for the PDF of an invoice reminder |
| `pland invoice-reminders list` | GET | List invoice reminders |
| `pland invoice-reminders list-referenced-faktura-documents-for` | GET | List referenced documents |
| `pland invoice-reminders send` | POST | Send reminders via email |
| `pland invoice-reminders send-letters` | POST | Send invoice reminders as physical letters |
| `pland invoice-reminders update` | PATCH | Update invoice reminder |

## invoice-storno

Cancellation invoices (Stornorechnungen; API path stornos): PDF, XRechnung and ZUGFeRD, send.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland invoice-storno calculate-letter-price` | POST | Calculate the cost of sending cancellation invoices as letters |
| `pland invoice-storno count` | GET | Count storno documents |
| `pland invoice-storno create-add-documents` | POST | Add new documents to storno |
| `pland invoice-storno create-attach-documents` | POST | Attach documents to storno |
| `pland invoice-storno create-pdf` | POST | Generate combined PDF for multiple storno documents |
| `pland invoice-storno create-pdf-by-id` | POST | Generate PDF for specific storno document |
| `pland invoice-storno create-preview` | POST | Create preview of storno document |
| `pland invoice-storno create-send` | POST | Send storno documents via email |
| `pland invoice-storno delete` | DELETE | Delete storno document |
| `pland invoice-storno download-einvoice-report` | GET | Download the e-invoice validation report of a cancellation invoice |
| `pland invoice-storno generate-xinvoice` | POST | Generate XRechnung XML for cancellation invoices |
| `pland invoice-storno generate-zip` | POST | Download several cancellation invoices as a ZIP archive |
| `pland invoice-storno generate-zugferd-pdf` | POST | Generate ZUGFeRD PDFs for cancellation invoices |
| `pland invoice-storno get` | GET | Get storno document details |
| `pland invoice-storno get-distinct-values` | GET | Distinct values for a storno field |
| `pland invoice-storno get-pdf-url` | POST | Get a download URL for the PDF of a cancellation invoice |
| `pland invoice-storno get-referenced-faktura-documents` | GET | Get referenced documents for storno |
| `pland invoice-storno list` | GET | List storno documents |
| `pland invoice-storno send-letters` | POST | Send cancellation invoices as physical letters |
| `pland invoice-storno send-with-xrechnung` | POST | Send cancellation invoices by email with XRechnung attachments |
| `pland invoice-storno send-with-zugferd` | POST | Send cancellation invoices by email as ZUGFeRD PDFs |
| `pland invoice-storno update` | PATCH | Update storno document |

## invoice-templates

Invoice templates (Rechnungsvorlagen).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland invoice-templates create` | POST | Create invoice template |
| `pland invoice-templates delete` | DELETE | Delete invoice template |
| `pland invoice-templates get` | GET | Get invoice template |
| `pland invoice-templates get-distinct-values` | GET | Get distinct field values |
| `pland invoice-templates list` | GET | List invoice templates |
| `pland invoice-templates update` | PATCH | Update invoice template |

## jobs

Jobs (Einsätze): scheduled work per employee and object, calendar, open jobs, target times.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland jobs calculate-target-times-and-allowed-times-for-user-ids` | POST | Calculate user target and allowed times |
| `pland jobs change-accepted-status` | PATCH | Change job accepted status |
| `pland jobs check-user-capacity` | POST | Check user job capacity |
| `pland jobs create` | POST | Create a job |
| `pland jobs delete` | DELETE | Delete a job |
| `pland jobs get-contract-time` | POST | Get the contractual working time of employees |
| `pland jobs get-notification-mute` | GET | Check whether job notifications are paused |
| `pland jobs get-open` | GET | Get open jobs |
| `pland jobs get-overview` | GET | Get the job overview of a day |
| `pland jobs get-status-list-for` | GET | Get job status list |
| `pland jobs get-status-list-for-object` | GET | Get job status list for object |
| `pland jobs get-time-tracking-for` | GET | Get time tracking entries for a job |
| `pland jobs in-time-frame` | POST | Get jobs in a specific time frame |
| `pland jobs list` | GET | List all jobs |
| `pland jobs list-by-assignment` | GET | List jobs by assignment |
| `pland jobs list-for-object` | GET | List jobs for object |
| `pland jobs list-for-user` | GET | List jobs for user |
| `pland jobs load-calendar-data` | POST | Load calendar data |
| `pland jobs load-resources-and-calendar-data` | POST | Load resources and calendar data |
| `pland jobs mark-as-started` | POST | Mark job as started |
| `pland jobs patch` | PATCH | Update a job |
| `pland jobs patch-old` | PATCH | Update a job (legacy) |
| `pland jobs set-notification-mute` | PUT | Pause or resume job notifications |
| `pland jobs view` | GET | Get job by ID |

## leave-notices

Leave notices: tell employees about remaining vacation and when it expires (Urlaubsverfall).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland leave-notices acknowledge` | POST | Acknowledge a leave notice as the employee |
| `pland leave-notices get-document` | GET | Download a leave notice as PDF |
| `pland leave-notices get-overview` | GET | List the leave notices of all employees |
| `pland leave-notices mark-opened` | POST | Mark a leave notice as opened |
| `pland leave-notices record-letter` | POST | Record that a leave notice was handed over as a letter |
| `pland leave-notices send` | POST | Send leave notices to employees |

## logbuch

Logbuch, the record chat: messages, notes, threads, pins, subscribers.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland logbuch delete-message` | DELETE | Delete a message |
| `pland logbuch get-users-with-access-to-chat` | GET | Get users with access to a chat |
| `pland logbuch list-for-chat` | GET | List messages for chat |
| `pland logbuch list-removable-chat-channel-members` | GET | List members that can be removed from a chat channel |
| `pland logbuch mark-messages-as-read` | POST | Mark messages as read |
| `pland logbuch patch-message` | PATCH | Update a message |
| `pland logbuch pin-message` | POST | Pin or unpin a message |
| `pland logbuch send-chat-message` | POST | Send a chat message |
| `pland logbuch send-note-message` | POST | Send a note message |
| `pland logbuch send-thread-message` | POST | Send a thread message |
| `pland logbuch subscribe-users-to-chat` | POST | Subscribe users to a chat |
| `pland logbuch sync-chat-channel` | POST | Sync a chat channel |
| `pland logbuch unsubscribe-users-from-chat` | POST | Unsubscribe users from a chat |
| `pland logbuch view-chat` | GET | View chat details |

## maps

Route maps: best order of stops, resolve points, render a map.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland maps get-route` | POST | Render a map of a route |
| `pland maps optimize-route` | POST | Find the best order of stops for a route |
| `pland maps resolve-route` | POST | Resolve the points of a route |

## material-orders

Material orders (Materialbestellungen; API path orders): items, budget, PDF, finish.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland material-orders change-budget` | PATCH | Change order items budget or adds article if missing |
| `pland material-orders count` | GET | Count orders |
| `pland material-orders count-new` | GET | Count new orders |
| `pland material-orders delete` | DELETE | Delete order |
| `pland material-orders get` | GET | Get order by ID |
| `pland material-orders get-distinct-values` | GET | Get distinct values for orders |
| `pland material-orders get-or-create-chat` | POST | Get/create material order chat |
| `pland material-orders get-pdf` | GET | Generate order PDF |
| `pland material-orders list` | GET | List all orders |
| `pland material-orders remove-item` | DELETE | Remove order item |
| `pland material-orders set-finished` | PATCH | Mark a material order as finished |
| `pland material-orders update` | PATCH | Update order |

## notifications

In-app notifications (Benachrichtigungen) of the current user: list, count, read state.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland notifications all-entities-count` | GET | Count all entity types |
| `pland notifications count-user` | GET | Count new notifications |
| `pland notifications get-all` | GET | Get all notifications |
| `pland notifications mark-as-checked` | POST | Mark notification as checked |
| `pland notifications mark-as-read` | POST | Mark notification as read |
| `pland notifications mark-as-un-read` | POST | Mark notification as unread |

## nps

pland's own NPS survey: answer or skip.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland nps skip-survey` | POST | Record that the user skipped pland's NPS survey |
| `pland nps submit-score` | POST | Submit an answer to pland's NPS survey |

## offers

Offers (Angebote): create, PDF, send, accept or decline, link to assignments and invoices.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland offers add-documents-to` | POST | Add documents |
| `pland offers attach-documents-to` | POST | Attach documents |
| `pland offers calculate-letter-price` | POST | Calculate letter price |
| `pland offers count` | GET | Count offers |
| `pland offers create` | POST | Create offer |
| `pland offers create-preview` | POST | Create offer preview |
| `pland offers delete` | DELETE | Delete offer |
| `pland offers duplicate` | POST | Duplicate offers |
| `pland offers generate-assignment-confirmations` | POST | Generate assignment confirmations |
| `pland offers generate-combined-pdf` | POST | Generate combined offers PDF |
| `pland offers generate-pdf` | POST | Generate offer PDF |
| `pland offers generate-zip` | POST | Generate offers ZIP |
| `pland offers get` | GET | Get offer by ID |
| `pland offers get-distinct-values` | GET | Get distinct field values |
| `pland offers get-last-number` | GET | Get last offer number |
| `pland offers get-or-create-chat` | POST | Get/create offer chat |
| `pland offers get-partial-invoices-for` | GET | Get partial invoices |
| `pland offers get-pdf-url` | POST | Get a download URL for the PDF of an offer |
| `pland offers get-template` | GET | Get an offer template |
| `pland offers link-to-assignment` | POST | Link offer to assignment |
| `pland offers link-to-invoice` | POST | Link offer to invoice |
| `pland offers list` | GET | List offers |
| `pland offers list-referenced-faktura-documents-for` | GET | List related documents |
| `pland offers list-templates` | GET | List offer templates |
| `pland offers send` | POST | Send offers |
| `pland offers send-letters` | POST | Send offer letters |
| `pland offers set-fixed` | POST | Set offers to fixed/open |
| `pland offers set-to-accepted` | POST | Set offers to accepted |
| `pland offers set-to-declined` | POST | Set offers to declined |
| `pland offers update` | PATCH | Update offer |

## paula

Paula phone assistant setup: agents, workflows, opening hours, connectors.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland paula create-connector` | POST | Add a connector that gives Paula access to an external service |
| `pland paula create-opening-hours` | POST | Create opening hours for the Paula phone assistant |
| `pland paula create-workflow` | POST | Create a workflow that Paula follows on its own |
| `pland paula delete-connector` | DELETE | Delete a Paula connector |
| `pland paula get-connector` | GET | Get a Paula connector |
| `pland paula get-opening-hours` | GET | Get opening hours of the Paula phone assistant |
| `pland paula get-workflow` | GET | Get a workflow of the Paula phone assistant |
| `pland paula list-agents` | GET | List the company's Paula phone agents |
| `pland paula list-connector-catalog` | GET | List the connectors that can be set up for Paula |
| `pland paula list-connectors` | GET | List the connectors Paula can use |
| `pland paula list-opening-hours` | GET | List the opening hours of the Paula phone assistant |
| `pland paula list-workflows` | GET | List the workflows of the Paula phone assistant |
| `pland paula refresh-connector` | POST | Reload a connector's tools from the external service |
| `pland paula start-connector-oauth` | POST | Start the OAuth login for a Paula connector |
| `pland paula toggle-agent-consent` | PATCH | Turn the caller consent notice of a Paula agent on or off |
| `pland paula update-agent` | PATCH | Update a Paula phone agent's instructions or billing type |
| `pland paula update-connector` | PATCH | Update a Paula connector's tools and sharing |
| `pland paula update-opening-hours` | PATCH | Update opening hours of the Paula phone assistant |
| `pland paula update-workflow` | PATCH | Update a workflow that Paula follows on its own |

## pay-type-templates

Ready-made pay type templates (Lohnarten-Vorlagen): preview and apply.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland pay-type-templates apply` | POST | Apply a pay type template |
| `pland pay-type-templates get-preview` | POST | Preview a pay type template |
| `pland pay-type-templates list` | GET | List pay type templates |

## pay-types

Pay types (Lohnarten) for salaries and absences.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland pay-types create-absence` | POST | Create absence pay type |
| `pland pay-types create-salary` | POST | Create salary pay type |
| `pland pay-types delete` | DELETE | Delete pay type |
| `pland pay-types get` | GET | Get pay type |
| `pland pay-types get-absences` | GET | List absence pay types |
| `pland pay-types get-salaries` | GET | List salary pay types |
| `pland pay-types update` | PATCH | Update pay type |

## payment-methods

Payment methods (Zahlungsarten).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland payment-methods create` | POST | Create payment method |
| `pland payment-methods delete` | DELETE | Delete payment method |
| `pland payment-methods list` | GET | List payment methods |
| `pland payment-methods update` | PATCH | Update payment method |

## payment-terms

Payment terms (Zahlungsbedingungen).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland payment-terms create` | POST | Create payment term |
| `pland payment-terms delete` | DELETE | Delete payment term |
| `pland payment-terms get` | GET | Get payment term |
| `pland payment-terms list` | GET | List payment terms |
| `pland payment-terms update` | PATCH | Update payment term |

## payments

Payments (Zahlungseingänge) booked against invoices.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland payments create-invoice` | POST | Create payment for invoice |
| `pland payments delete` | DELETE | Delete payment |
| `pland payments get` | GET | List payments |
| `pland payments get-by-id` | GET | Get payment details |
| `pland payments update` | PATCH | Update payment |

## pland-products

pland staff only: book or cancel pland products and demo invitations for a company.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland pland-products activate` | POST | Book pland products for a company (changes what it pays) |
| `pland pland-products create-demo-invitation` | POST | Invite a company to a pland product demo |
| `pland pland-products deactivate` | POST | Cancel pland products for a company (changes what it pays) |
| `pland pland-products get-demo-invitation` | GET | Show a company's pland demo invitation |
| `pland pland-products list` | GET | List a company's pland products and licences |
| `pland pland-products revoke-demo-invitation` | POST | Revoke a company's pland demo invitation |

## push-notifications

Push notifications of the current user: list, mark read, delete.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland push-notifications delete` | POST | Delete notifications |
| `pland push-notifications delete-all` | DELETE | Delete all notifications |
| `pland push-notifications delete-all-read` | DELETE | Delete all read notifications |
| `pland push-notifications list` | GET | List notifications |
| `pland push-notifications mark-all-as-read` | POST | Mark all notifications as read |
| `pland push-notifications mark-as-read` | POST | Mark notifications as read |
| `pland push-notifications mark-as-unread` | POST | Mark notifications as unread |

## qr

Render text as a QR code.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland qr get-code` | GET | Render text as a QR code |

## quality-control

Quality control (Qualitätskontrolle): assessments of objects, with images.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland quality-control create` | POST | Create quality control entry |
| `pland quality-control delete` | DELETE | Delete a quality control |
| `pland quality-control get` | GET | Get quality control entry |
| `pland quality-control list` | GET | List quality control entries |

## rule-suggestions

Rules Paula suggested from earlier decisions: accept or dismiss.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland rule-suggestions accept` | POST | Accept a rule Paula suggested |
| `pland rule-suggestions dismiss` | POST | Dismiss a rule Paula suggested |
| `pland rule-suggestions list-pending` | GET | List the rules Paula suggested that wait for an answer |

## salary

Payroll rows (Lohn) per employee and job: hours, wages, release, lock, export.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland salary assign-time-tracking-to` | POST | Link a time tracking entry to its salary entry |
| `pland salary delete` | DELETE | Delete salary |
| `pland salary export-for-objects` | POST | Export salary data for objects |
| `pland salary export-rows` | POST | Export salary rows |
| `pland salary export-rows-in-background` | POST | Export salary rows in background |
| `pland salary export-salaries-for-users` | POST | Export the salary list of all employees |
| `pland salary get` | GET | Get salary by ID |
| `pland salary get-chat` | POST | Get or create salary chat |
| `pland salary get-groups` | POST | Get salary groups |
| `pland salary get-overview-for-objects` | POST | Get salary overview for objects |
| `pland salary get-overview-for-users` | POST | Get salary overview for users |
| `pland salary get-user-absence-salaries` | GET | Get user absence salaries |
| `pland salary get-user-salaries` | GET | Get user salaries |
| `pland salary list-salaries` | GET | List Salary |
| `pland salary lock-many-salaries` | POST | Lock several salary entries |
| `pland salary release-all-times-in-time-frame` | POST | Release all times in time frame |
| `pland salary release-job-occurrences` | POST | Release job occurrences |
| `pland salary release-using-job` | POST | Release salary using job |
| `pland salary release-using-time-tracking` | POST | Release salary using time tracking |
| `pland salary update` | PATCH | Update salary |

## search

Global search across all record types.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland search perform-global` | GET | Perform Global Search |

## service-products

Service products (Leistungen): products billed by time or effort, with a wage cost factor.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland service-products count` | GET | Count service products |
| `pland service-products create` | POST | Create a new service product |
| `pland service-products delete` | DELETE | Delete service product |
| `pland service-products get` | GET | Get service product by ID |
| `pland service-products get-distinct-values` | GET | Get distinct values for service products |
| `pland service-products get-last-number` | GET | Get last service product number |
| `pland service-products list` | GET | List all service products |
| `pland service-products update` | PATCH | Update service product |

## service-report

Service reports (Leistungsnachweise; API path serviceReports): create, sign, PDF, send, invoice.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland service-report add-documents-to` | POST | Add documents to service report |
| `pland service-report attach-documents-to` | POST | Attach documents to service report |
| `pland service-report attach-to-invoice` | POST | Add service reports to an existing invoice |
| `pland service-report create` | POST | Create service report |
| `pland service-report create-from-app` | POST | Create service report from app |
| `pland service-report create-invoices-from` | POST | Create invoices from service reports |
| `pland service-report delete` | DELETE | Delete service report |
| `pland service-report duplicate-many` | POST | Duplicate several service reports |
| `pland service-report generate-pdf` | POST | Generate one PDF that contains several service reports |
| `pland service-report generate-preview` | POST | Render a draft service report as a PDF preview |
| `pland service-report get` | GET | Get service report |
| `pland service-report get-count` | GET | Get service report count |
| `pland service-report get-distinct-values` | GET | Distinct values for a service report field |
| `pland service-report get-last-number` | GET | Get last service report number |
| `pland service-report get-pdf-url` | POST | Get a download URL for the PDF of a service report |
| `pland service-report get-template` | GET | Get a service report template |
| `pland service-report get-user` | GET | Get user service reports |
| `pland service-report list` | GET | List service reports |
| `pland service-report list-referenced-faktura-documents` | GET | List referenced faktura documents |
| `pland service-report list-templates` | GET | List service report templates |
| `pland service-report realize-positions` | POST | Turn service report positions into invoice positions |
| `pland service-report send` | POST | Send service reports by email |
| `pland service-report set-fixed` | POST | Set service reports to fixed |
| `pland service-report set-many-to-faktured` | POST | Mark several service reports as invoiced |
| `pland service-report set-to-faktured` | POST | Set service report to faktured |
| `pland service-report set-to-finished` | POST | Set service reports to finished |
| `pland service-report sign` | POST | Sign service report |
| `pland service-report update` | PATCH | Update service report |
| `pland service-report zip` | POST | Download several service reports as a ZIP archive |

## settings

Company settings: e-invoice upgrade, direct debit, leave policy and migration, access groups, time tracking.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland settings announce-company-einvoice-recheck` | GET | Announce an e-invoice recheck after editing the company |
| `pland settings announce-customer-einvoice-recheck` | GET | Announce an e-invoice recheck after editing a customer |
| `pland settings announce-einvoice-config-einvoice-recheck` | GET | Announce an e-invoice recheck after editing an e-invoice configuration |
| `pland settings announce-invoice-template-einvoice-recheck` | GET | Announce an e-invoice recheck after editing an invoice template |
| `pland settings announce-object-einvoice-recheck` | GET | Announce an e-invoice recheck after editing an object (customer site) |
| `pland settings announce-tax-rate-einvoice-recheck` | GET | Announce an e-invoice recheck after editing a tax rate |
| `pland settings apply-einvoice-upgrade-direct-debit-file` | POST | Apply an uploaded direct debit mandate file |
| `pland settings apply-einvoice-upgrade-extra-fields` | POST | Apply the extra fields setup of the e-invoice upgrade |
| `pland settings apply-einvoice-upgrade-import` | POST | Apply the import of the e-invoice upgrade |
| `pland settings apply-einvoice-upgrade-mandates` | POST | Apply mandate data to customers |
| `pland settings confirm-einvoice-upgrade-direct-debit` | POST | Confirm the direct debit step of the e-invoice upgrade |
| `pland settings confirm-einvoice-upgrade-direct-debit-templates` | POST | Confirm the invoice templates for direct debit |
| `pland settings confirm-einvoice-upgrade-own-marking` | POST | Confirm the customer marking step of the e-invoice upgrade |
| `pland settings convert-einvoice-upgrade-assignments` | POST | Convert assignments in the e-invoice upgrade |
| `pland settings convert-einvoice-upgrade-direct-debit-assignments` | POST | Convert direct debit assignments in the e-invoice upgrade |
| `pland settings create-access-group` | POST | Create an access group |
| `pland settings decide-einvoice-upgrade-customers` | POST | Set how invoices reach the given customers |
| `pland settings delete-einvoice-upgrade-extra-fields-config` | DELETE | Delete an e-invoice extra fields configuration |
| `pland settings fill-leave-missing-workdays` | POST | Fill in missing working days for the leave migration |
| `pland settings get-access-group` | GET | Get an access group |
| `pland settings get-einvoice-blocking` | GET | Check whether invoicing is blocked by the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-direct-debit` | GET | Get the direct debit step of the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-extra-fields` | GET | Get the extra fields step of the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-general` | GET | Get the general step of the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-mandate-mapping` | GET | Get the mandate field mapping of the direct debit step |
| `pland settings get-einvoice-upgrade-status` | GET | Get the state of the e-invoice upgrade |
| `pland settings get-leave` | GET | Get the leave settings |
| `pland settings get-leave-absence-categories` | GET | List absence types with their leave category |
| `pland settings get-leave-migration` | GET | Get the state of the leave migration |
| `pland settings get-leave-missing-workdays` | GET | List contract versions without working days |
| `pland settings get-leave-policy-preset` | GET | Get a country preset of the leave policy |
| `pland settings get-leave-shadow-report` | GET | Get the shadow report of the leave migration |
| `pland settings get-time-tracking` | GET | Get the time tracking settings |
| `pland settings list-access-groups-with-default-groups` | GET | List access groups including the default groups |
| `pland settings list-einvoice-upgrade-assignment` | GET | List assignments with their own e-invoice settings |
| `pland settings list-einvoice-upgrade-assignments` | GET | List assignments to convert in the e-invoice upgrade |
| `pland settings list-einvoice-upgrade-customer-values` | GET | List e-invoice data of business and authority customers |
| `pland settings list-einvoice-upgrade-customers` | GET | List customers in the e-invoice upgrade |
| `pland settings list-einvoice-upgrade-direct-debit-customer-assignments` | GET | List assignments of direct debit customers |
| `pland settings list-einvoice-upgrade-direct-debit-customers` | GET | List direct debit customers in the e-invoice upgrade |
| `pland settings list-einvoice-upgrade-direct-debit-templates` | GET | List invoice templates for the direct debit step |
| `pland settings list-einvoice-upgrade-extra-fields-assignments` | GET | List assignments that use an e-invoice configuration |
| `pland settings list-einvoice-upgrade-extra-fields-targets` | GET | List targets for the extra e-invoice fields |
| `pland settings list-einvoice-upgrade-templates` | GET | List invoice templates in the e-invoice upgrade |
| `pland settings list-leave-policy-versions` | GET | List the versions of the leave policy |
| `pland settings preview-einvoice-upgrade-direct-debit-file` | POST | Preview an uploaded direct debit mandate file |
| `pland settings preview-einvoice-upgrade-import` | POST | Preview the import of the e-invoice upgrade |
| `pland settings probe-einvoice-upgrade` | POST | Check the e-invoice master data |
| `pland settings probe-einvoice-upgrade-customer` | POST | Recheck the e-invoice master data of a customer |
| `pland settings publish-leave-policy` | POST | Publish a new leave policy version |
| `pland settings read-einvoice-upgrade-direct-debit-file` | POST | Read a direct debit mandate file |
| `pland settings read-einvoice-upgrade-import` | POST | Read the import files of the e-invoice upgrade |
| `pland settings reopen-einvoice-upgrade-direct-debit` | POST | Reopen the direct debit step of the e-invoice upgrade |
| `pland settings reopen-einvoice-upgrade-own-marking` | POST | Reopen the customer marking step of the e-invoice upgrade |
| `pland settings request-leave-migration-from-admins` | POST | Ask the admins to run the leave migration |
| `pland settings resolve-einvoice-upgrade-extra-fields` | POST | Resolve the extra fields choice of the e-invoice upgrade |
| `pland settings save-einvoice-upgrade-assignment-value` | PATCH | Set an e-invoice field of an assignment |
| `pland settings save-einvoice-upgrade-customer-value` | PATCH | Set an e-invoice field of a customer |
| `pland settings save-einvoice-upgrade-general` | PATCH | Save the company data of the e-invoice upgrade |
| `pland settings save-einvoice-upgrade-recipient` | PUT | Set the e-invoice recipient of a customer |
| `pland settings save-leave-absence-categories` | POST | Save the leave category of absence types |
| `pland settings save-leave-negative-balance` | PUT | Set whether vacation balances may go negative |
| `pland settings save-salary` | POST | Save the salary settings |
| `pland settings set-absence-emails-activated` | POST | Turn the absence emails on or off |
| `pland settings set-absence-emails-text` | POST | Set the text of the absence emails |
| `pland settings set-absence-vacation` | POST | Save the vacation settings |
| `pland settings set-einvoice-upgrade-creditor-id` | POST | Set the SEPA creditor ID |
| `pland settings set-einvoice-upgrade-direct-debit-answer` | POST | Answer whether the company uses direct debit |
| `pland settings set-einvoice-upgrade-direct-debit-excluded` | POST | Exclude a customer from the direct debit step |
| `pland settings set-einvoice-upgrade-extra-fields-answer` | POST | Answer whether extra e-invoice fields are needed |
| `pland settings set-einvoice-upgrade-extra-fields-assignment-template` | POST | Set the invoice template of an assignment |
| `pland settings set-einvoice-upgrade-import-mandate-reference-source` | POST | Set where imported mandate references come from |
| `pland settings set-einvoice-upgrade-standard-terms` | PUT | Set the standard terms of the e-invoice |
| `pland settings start-einvoice-upgrade` | POST | Start the e-invoice upgrade |
| `pland settings start-leave-migration` | POST | Start the leave migration |
| `pland settings switch-einvoice-upgrade-private-only` | POST | Mark the company as invoicing private persons only |
| `pland settings switch-leave-engine` | POST | Switch the leave engine |
| `pland settings switch-to-einvoice-v2` | POST | Switch the company to e-invoicing v2 |
| `pland settings update-access-group` | PATCH | Update an access group |
| `pland settings update-einvoice-upgrade-extra-fields-config` | PATCH | Update an e-invoice extra fields configuration |
| `pland settings update-time-tracking` | POST | Update the time tracking settings |

## signals

Signals: things Paula noticed in the company's data that need attention.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland signals get-dashboard` | GET | Show the overview of Paula's signals |
| `pland signals list-items` | GET | List Paula's signals of one type |

## signing

Digital signatures (Unterschriften) on jobs and assignments.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland signing create` | POST | Create a new signing |
| `pland signing list-for-assignment` | GET | List signings for an assignment |
| `pland signing list-for-job` | GET | List signings for a job |

## sms

Callbacks for the SMS provider (status, clicked link); not for sending.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland sms callback` | POST | SMS status callback |
| `pland sms track-clicked-link` | POST | Track clicked SMS link |

## subscription

pland staff only: schedule a soft or full block of a company's account.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland subscription schedule-hard-ban` | POST | Schedule a full block of a company's pland account |
| `pland subscription schedule-soft-ban` | POST | Schedule a soft block of a company's pland account |

## suppliers

Suppliers (Lieferanten).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland suppliers create` | POST | Create supplier |
| `pland suppliers delete` | DELETE | Delete supplier |
| `pland suppliers get` | GET | Get supplier |
| `pland suppliers get-last-number` | GET | Get last supplier number |
| `pland suppliers list` | GET | List suppliers |
| `pland suppliers update` | PATCH | Update supplier |

## support

pland staff only: companies, Paula billing and token prices, registries, review tools.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland support apply-billing-change` | POST | Apply a change to how pland bills a company |
| `pland support delete-token-billing-model-price` | DELETE | Delete the token price of an AI model |
| `pland support generate-init-data` | POST | Create the standard data and settings for the company |
| `pland support generate-paula-company-description` | POST | Let AI write a company description for Paula |
| `pland support get-billing-audit` | GET | Show the change log of a company's pland billing |
| `pland support get-paula-billing` | GET | Show a company's Paula billing |
| `pland support get-paula-conversation-trace` | GET | Show the technical trace of a Paula chat |
| `pland support get-registry-current` | GET | Show the current version of a global registry |
| `pland support get-registry-history` | GET | Show the history of a global registry |
| `pland support get-token-billing` | GET | Show how Paula usage is turned into billed tokens |
| `pland support grant-paula-tokens` | POST | Credit free Paula tokens to a company |
| `pland support list-call-ratings` | GET | List AI ratings of Paula calls |
| `pland support list-companies` | GET | List all companies on pland |
| `pland support list-company-users` | GET | List the users of a company |
| `pland support list-paula-conversation-messages` | GET | List the messages of a Paula chat for review |
| `pland support list-paula-conversations` | GET | List Paula assistant chats for review |
| `pland support list-registries` | GET | List pland's global registries |
| `pland support normalize-paula-phones` | POST | Normalise a company's stored phone numbers for Paula |
| `pland support patch-token-billing-policy` | PATCH | Change how Paula usage is turned into billed tokens |
| `pland support preview-billing-change` | POST | Preview a change to how pland bills a company |
| `pland support provision-paula-manually` | POST | Set the phone number of a company's Paula by hand |
| `pland support put-token-billing-model-price` | PUT | Set the token price of an AI model |
| `pland support rerate-all-company-calls` | POST | Re-run the AI rating of Paula calls of all companies |
| `pland support retry-paula-deprovisioning` | POST | Retry removing a company's Paula phone setup |
| `pland support retry-paula-provisioning` | POST | Retry setting up a company's Paula phone assistant |
| `pland support seed-token-billing-model-prices` | POST | Fill in the default token prices of AI models |
| `pland support send-intercom-event` | POST | Send a user event to Intercom |
| `pland support set-company-is-demo` | PATCH | Mark a company as a demo company or not |
| `pland support set-company-user` | POST | Change which user pland support acts as in a company |
| `pland support update-company-settings` | PATCH | Change a company's support-only settings |
| `pland support update-intercom-user` | POST | Update a user's data in Intercom |

## surcharges

Surcharges (Zuschläge): extra pay rules by time, activity type or holiday.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland surcharges create` | POST | Create surcharge |
| `pland surcharges delete` | DELETE | Delete surcharge |
| `pland surcharges get` | GET | Get surcharge by ID |
| `pland surcharges list` | GET | List surcharges |
| `pland surcharges update` | PATCH | Update surcharge |
| `pland surcharges update-many` | PATCH | Batch update surcharges |
| `pland surcharges update-pay-type-relation` | POST | Add or remove pay types on several surcharges |

## task-automations

Paula automations: tasks Paula runs on its own, schedules, trial runs, limits.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland task-automations apply-setup` | POST | Set up several Paula automations at once |
| `pland task-automations create` | POST | Create an automation that Paula runs on its own |
| `pland task-automations delete` | DELETE | Delete a Paula automation |
| `pland task-automations get` | GET | Get a Paula automation |
| `pland task-automations get-limits` | GET | Show the limits of Paula's automations |
| `pland task-automations get-quota` | GET | Show how much of the automation quota is used |
| `pland task-automations get-setup` | GET | Show the Paula setup with suggested automations |
| `pland task-automations get-trial` | GET | Get the open trial run of a Paula automation |
| `pland task-automations list` | GET | List Paula's automations |
| `pland task-automations list-awaiting-setup` | GET | List automations that wait for their setup |
| `pland task-automations list-types` | GET | List the kinds of automation Paula offers |
| `pland task-automations list-upcoming-runs` | GET | List the automation runs coming up next |
| `pland task-automations preview-state-check` | POST | Preview the pre-check of a Paula automation |
| `pland task-automations run-now` | POST | Run a Paula automation now |
| `pland task-automations start-trial` | POST | Start a trial run of a Paula automation |
| `pland task-automations update` | PATCH | Update a Paula automation (on/off, autonomy) |

## task-runs

Runs of Paula automations: approve, answer, snooze, discard.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland task-runs answer-position` | POST | Answer Paula's question about one position of a run |
| `pland task-runs confirm-trial` | POST | Confirm a trial run and let the automation go live |
| `pland task-runs decide` | POST | Approve or reject what Paula proposes in a run |
| `pland task-runs delete` | DELETE | Delete a run of a Paula automation |
| `pland task-runs discard-trial` | POST | Discard a trial run of a Paula automation |
| `pland task-runs get` | GET | Get a run of a Paula automation |
| `pland task-runs get-open-count` | GET | Count Paula's open task runs |
| `pland task-runs list` | GET | List runs of Paula's automations |
| `pland task-runs set-revision-scope` | PUT | Choose which positions of a run Paula should redo |
| `pland task-runs snooze` | POST | Snooze a run of a Paula automation |

## task-types

Task types (Aufgabentypen).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland task-types create` | POST | Create a new task type |
| `pland task-types delete` | DELETE | Deletes a task type |
| `pland task-types get` | GET | Get task type |
| `pland task-types list` | GET | List task types |
| `pland task-types update` | PATCH | Update task type |

## tasks

Tasks (Aufgaben): status, completion, kanban board, task templates.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland tasks complete` | POST | Complete task |
| `pland tasks count-new` | GET | Count new tasks |
| `pland tasks create` | POST | Create task |
| `pland tasks create-template` | POST | Create a task template |
| `pland tasks delete` | DELETE | Delete a task |
| `pland tasks delete-multiple` | POST | Delete multiple tasks |
| `pland tasks delete-template` | DELETE | Delete a task template |
| `pland tasks generate-from-template` | POST | Generate tasks from a task template now |
| `pland tasks get` | GET | Get task |
| `pland tasks get-forms` | GET | Task forms |
| `pland tasks get-template` | GET | Get a task template |
| `pland tasks list` | GET | List tasks |
| `pland tasks list-templates` | GET | List task templates |
| `pland tasks load-kanban-data` | POST | Load tasks for the kanban board |
| `pland tasks resolve` | POST | Resolve task |
| `pland tasks update` | PATCH | Update task |
| `pland tasks update-status` | POST | Change the status of a task |
| `pland tasks update-template` | PATCH | Update a task template |

## tax-rates

Tax rates (Steuersätze) and the default rate.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland tax-rates create` | POST | Create tax rate |
| `pland tax-rates delete` | DELETE | Delete tax rate |
| `pland tax-rates get` | GET | Get tax rate by ID |
| `pland tax-rates get-default` | GET | Get default tax rate |
| `pland tax-rates list` | GET | List tax rates |
| `pland tax-rates update` | PATCH | Update tax rate |

## team-chats

Team chats: people and groups to add, Paula suggestions, voice transcription.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland team-chats get-suggestion-counts` | GET | Count open Paula suggestions per team chat |
| `pland team-chats list-people` | GET | List the people available for team chats |
| `pland team-chats list-people-groups` | GET | List employee groups for starting a team chat |
| `pland team-chats list-people-ids` | GET | List IDs of people available for team chats |
| `pland team-chats list-suggestions` | GET | List Paula suggestions for team chats |
| `pland team-chats set-suggestion-status` | PATCH | Close, ignore or reopen a Paula chat suggestion |
| `pland team-chats transcribe-message` | POST | Transcribe a voice message in the team chat |

## templates

Document templates (Vorlagen), and documents generated from them.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland templates count` | GET | Count document templates |
| `pland templates create` | POST | Create a document template |
| `pland templates download` | GET | Generate and download documents from a template |
| `pland templates get` | GET | Get a document template |
| `pland templates list` | GET | List document templates |
| `pland templates update` | PATCH | Update a document template |

## time-tracking

Time tracking (Zeiterfassung): start, stop, entries per user or job, approval state.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland time-tracking add-manually` | POST | Add time tracking manually (deprecated) |
| `pland time-tracking can-be-approved-by-target` | GET | Check if time tracking can be approved by target time |
| `pland time-tracking cancel` | POST | Cancel time tracking entry |
| `pland time-tracking count-new` | GET | Count new time trackings |
| `pland time-tracking filter` | GET | Filter time tracking entries |
| `pland time-tracking get-active` | GET | Get active time tracking status |
| `pland time-tracking get-not-approved-stamps` | GET | Get not approved time tracking entries |
| `pland time-tracking get-timesheet` | GET | Get a time tracking entry |
| `pland time-tracking list-from-user` | GET | Get time tracking entries for a user |
| `pland time-tracking start-for-job` | POST | Start time tracking for a job |
| `pland time-tracking start-simple` | POST | Start simple time tracking |
| `pland time-tracking stop` | POST | Stop active time tracking |
| `pland time-tracking sync-offline` | POST | Sync single offline time tracking |
| `pland time-tracking un-cancel` | POST | Restore cancelled time tracking entry |

## upload

Uploads: images, CSV imports, camt bank statements.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland upload building-keys-csv` | POST | Import building keys from a CSV file |
| `pland upload camt-transactions` | POST | camt v8 xml upload |
| `pland upload csv` | POST | CSV import for various entities |
| `pland upload get-image-safe` | GET | Get image by upload ID |
| `pland upload image` | POST | Image upload |
| `pland upload list` | GET | List all uploads |

## upsell

Interest in pland products, for pland's sales; books nothing.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland upsell request-faktura-from-admins` | POST | Ask the admins to book pland's invoicing module |
| `pland upsell track-interest` | POST | Record interest in a pland product offer (tracking only) |

## users

Employees (Mitarbeiter): master data, contract and payroll data versions (Vertrags- und Lohndaten), vacation account (Urlaubskonto), tags.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland users count` | GET | Count users |
| `pland users create` | POST | Create a new user |
| `pland users create-leave-correction` | POST | Book a correction on a vacation account |
| `pland users delete` | DELETE | Delete user |
| `pland users delete-planned-contract-version` | DELETE | Delete a planned contract version |
| `pland users filter` | POST | Filter users with advanced criteria |
| `pland users generate-password` | POST | Generate new password for user |
| `pland users get-all-employment-types` | GET | Get all employment types |
| `pland users get-available-tags` | GET | Get available user tags |
| `pland users get-by-id` | GET | Get user by ID |
| `pland users get-by-number` | GET | Get user by number |
| `pland users get-chat` | POST | Get or create user chat |
| `pland users get-distinct-values` | GET | Get user distinct values |
| `pland users get-last-number` | GET | Get last user number |
| `pland users get-leave-account` | GET | Get the vacation account of an employee |
| `pland users get-leave-events` | GET | List the vacation account entries of an employee |
| `pland users get-leave-periods` | GET | List the leave periods of an employee |
| `pland users get-own` | GET | Get the user the API key belongs to |
| `pland users get-past-contract-versions` | GET | List contract versions of an employee |
| `pland users get-self-salaries` | GET | List your own salary entries |
| `pland users list` | GET | List users |
| `pland users list-leave-notices-for` | GET | List the leave notices of an employee |
| `pland users move-planned-contract-version` | PATCH | Move a planned contract version to another date |
| `pland users preview-contract-version-leave` | POST | Preview the vacation effect of a contract change |
| `pland users publish-contract-version` | POST | Publish a new contract version |
| `pland users reverse-leave-event` | POST | Reverse a vacation account entry |
| `pland users send-smsto-all` | POST | Send SMS credentials to all users |
| `pland users set-device-token` | POST | Set device token for push notifications |
| `pland users set-home-location` | POST | Set user home location |
| `pland users set-last-time-active` | POST | Update user last active time |
| `pland users set-profile-image` | POST | Set user profile image |
| `pland users set-web-push-token` | POST | Set web push token for browser notifications |
| `pland users unassign-jobs-after-contract-end` | POST | Unassign an employee from jobs after their contract ends |
| `pland users update` | PATCH | Update user |
| `pland users update-many` | PATCH | Update multiple users |
| `pland users update-own-language` | POST | Change your own language |
| `pland users update-tag-relation` | POST | Add or remove tags on several employees |

## webhooks

Webhooks: list, create, update, delete.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland webhooks create` | POST | Create a new webhook |
| `pland webhooks delete` | DELETE | Delete customer object |
| `pland webhooks list` | GET | List Webhooks |
| `pland webhooks update` | PATCH | Update Webhook |

## webinars

pland's webinars.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland webinars has-new` | GET | Check whether there is a new pland webinar |
| `pland webinars list` | GET | List pland's webinars |

## wrapper-templates

Tour templates (Tourvorlagen; called wrapper templates in the API).

| Command | Methode | Beschreibung |
|---|---|---|
| `pland wrapper-templates create` | POST | Create a tour template |
| `pland wrapper-templates delete` | DELETE | Delete a tour template |
| `pland wrapper-templates get` | GET | Get a tour template |
| `pland wrapper-templates list` | GET | List tour templates |
| `pland wrapper-templates update` | PATCH | Update a tour template |

## wrappers

Tours (Touren; called wrappers in the API): jobs one team does on one date.

| Command | Methode | Beschreibung |
|---|---|---|
| `pland wrappers check-capacity` | POST | Check employee capacity for a tour |
| `pland wrappers create-from-template` | POST | Create a tour from a tour template |
| `pland wrappers delete` | DELETE | Delete a tour |
| `pland wrappers detach-job` | POST | Detach a job from a tour |
| `pland wrappers dissolve` | POST | Dissolve a tour |
| `pland wrappers duplicate` | POST | Duplicate a tour |
| `pland wrappers get` | GET | Get a tour |
| `pland wrappers list` | GET | List tours |
| `pland wrappers patch-v2` | PATCH | Update the schedule of a tour |
| `pland wrappers reassign` | POST | Reassign a tour to another employee |
| `pland wrappers reschedule` | POST | Reschedule tours |
| `pland wrappers update` | PATCH | Update a tour |
| `pland wrappers update-job-details` | POST | Update the jobs and route of a tour |
