# pland — Command-Referenz (generiert)

## absences

Absences (Abwesenheiten): vacation and sick leave, approval, replacements, vacation entitlements, statistics.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland absences approve` | POST | legacy | Approve absence |
| `pland absences approve-many` | POST | discovered | Approve several absences at once |
| `pland absences assign-replacements` | POST | legacy | Assign absence replacements |
| `pland absences assign-single-replacement` | PATCH | discovered | Assign one replacement for a job affected by an absence |
| `pland absences assign-wrapper` | POST | discovered | Hand a tour of an absent employee to another employee |
| `pland absences can-we-notify-customers-about` | GET | discovered | Check whether customers can be notified about an absence |
| `pland absences cancel` | POST | legacy | Cancel absence |
| `pland absences count` | GET | discovered | Count absences |
| `pland absences count-new` | GET | discovered | Count new absences |
| `pland absences create` | POST | documented | Create new absence |
| `pland absences create-for-multiple-users` | POST | discovered | Create the same absence for several employees |
| `pland absences create-holiday-claim` | POST | discovered | Add a vacation entitlement for an employee |
| `pland absences decline` | POST | legacy | Decline absence |
| `pland absences delete` | DELETE | legacy | Delete absence |
| `pland absences delete-holiday-claim` | DELETE | discovered | Delete a vacation entitlement |
| `pland absences delete-many` | POST | discovered | Delete several absences at once |
| `pland absences get` | GET | documented | Get Absence |
| `pland absences get-capacities` | GET | discovered | Get staff capacity per day in a period |
| `pland absences get-statistics` | GET | discovered | Get absence statistics for a year |
| `pland absences get-statistics-employees` | GET | discovered | List employees with their absence statistics |
| `pland absences get-type-usage` | GET | discovered | Get how often each absence type is used |
| `pland absences get-user-days-absent` | GET | legacy | Get user days absent |
| `pland absences get-user-vacation-days` | GET | legacy | Get user vacation days |
| `pland absences list` | GET | documented | List Absence |
| `pland absences list-holiday-claims` | GET | discovered | List vacation entitlements of employees |
| `pland absences list-personal` | GET | documented | List personal absences |
| `pland absences preview-days` | POST | discovered | Preview how many days an absence would take for an employee |
| `pland absences preview-days-for-multiple-users` | POST | discovered | Preview the absence day count for several employees |
| `pland absences recalculate-paid-time` | POST | discovered | Recalculate the paid time of an absence |
| `pland absences refresh-statistics` | POST | discovered | Recompute the absence statistics |
| `pland absences update` | PATCH | documented | Update absence |
| `pland absences update-holiday-claim` | PATCH | discovered | Update a vacation entitlement |

## activity-types

Activity types (Tätigkeiten): categories of work assigned to jobs.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland activity-types create` | POST | legacy | Create activity type |
| `pland activity-types delete` | DELETE | legacy | Delete activity type |
| `pland activity-types get` | GET | legacy | Get activity type |
| `pland activity-types list` | GET | legacy | List activity types |
| `pland activity-types update` | PATCH | legacy | Update activity type |

## api-keys

API keys of the company: list, create, rotate, expire.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland api-keys create-api-key` | POST | legacy | Create API Key |
| `pland api-keys delete-api-key` | DELETE | legacy | Expire API Key |
| `pland api-keys get-api-key` | GET | legacy | List API Keys |
| `pland api-keys update-api-key` | PATCH | legacy | Rotate API Key |

## articles

Articles (Artikel, Material): stock, default articles per budget, material for objects.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland articles become-default` | POST | legacy | Set article as default for a budget |
| `pland articles create-custom` | POST | documented | Create a new article (custom logic) |
| `pland articles delete` | DELETE | legacy | Delete article |
| `pland articles get` | GET | documented | Get article by ID |
| `pland articles get-distinct-values-custom` | GET | legacy | Get distinct values for articles (custom) |
| `pland articles get-last-number` | GET | documented | Get last article number |
| `pland articles is-default` | GET | legacy | Check if article is default |
| `pland articles list` | GET | documented | List all articles |
| `pland articles list-objects-for` | GET | legacy | List objects for an article |
| `pland articles order-material` | POST | documented | Order material for an object |
| `pland articles remove-as-default` | POST | discovered | Remove the default flag from several articles |
| `pland articles remove-default` | DELETE | legacy | Remove article as default |
| `pland articles set-as-default` | POST | discovered | Set several articles as default articles for a budget |
| `pland articles update` | PATCH | documented | Update article |
| `pland articles update-amount-in-stock` | PATCH | legacy | Update amount in stock for multiple articles |

## assets

Secure, time-limited URL for a stored file (asset).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland assets redirect-to-secure` | GET | legacy | Get secure asset URL |

## assignment-confirmations

Assignment confirmations (Auftragsbestätigungen): create, PDF, send by email or letter.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland assignment-confirmations add-documents-to` | POST | legacy | Add new documents |
| `pland assignment-confirmations attach-documents-to` | POST | legacy | Attach documents |
| `pland assignment-confirmations calculate-letter-price` | POST | discovered | Calculate the cost of sending assignment confirmations as letters |
| `pland assignment-confirmations create-preview` | POST | legacy | Create assignment confirmation preview |
| `pland assignment-confirmations delete` | DELETE | legacy | Delete assignment confirmation |
| `pland assignment-confirmations generate-combined-pdf` | POST | legacy | Generate combined PDF |
| `pland assignment-confirmations generate-single-pdf` | POST | legacy | Generate PDF for assignment confirmation |
| `pland assignment-confirmations get` | GET | legacy | Get assignment confirmation by ID |
| `pland assignment-confirmations get-pdf-url` | POST | discovered | Get a download URL for the PDF of an assignment confirmation |
| `pland assignment-confirmations list-referenced-documents` | GET | legacy | List referenced documents |
| `pland assignment-confirmations send` | POST | legacy | Send assignment confirmations |
| `pland assignment-confirmations send-letters` | POST | discovered | Send assignment confirmations as physical letters |

## assignments

Assignments (Aufträge): customer orders with their jobs, prices, recurring invoices and costs.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland assignments calculate-capacities` | POST | legacy | Calculate assignment capacities |
| `pland assignments calculate-covers` | POST | legacy | Calculate assignment coverage |
| `pland assignments count-with-filter` | GET | legacy | Count assignments with filter |
| `pland assignments create` | POST | discovered | Create an assignment |
| `pland assignments create-invoices-for` | POST | legacy | Create invoices for assignments |
| `pland assignments create-service-reports-for` | POST | legacy | Create service reports for assignments |
| `pland assignments delete` | DELETE | legacy | Delete assignment |
| `pland assignments duplicate` | POST | legacy | Duplicate assignments |
| `pland assignments generate-recurring-invoices` | POST | legacy | Generate recurring invoices (Debug) |
| `pland assignments get-cost-details` | POST | discovered | Get the cost breakdown of one assignment |
| `pland assignments get-costs` | POST | discovered | Get cost figures of assignments in a time frame |
| `pland assignments get-distinct-field-values` | GET | legacy | Get distinct field values |
| `pland assignments get-last-number` | GET | legacy | Get last assignment number |
| `pland assignments get-next-invoice-date-preview` | POST | legacy | Preview next invoice dates |
| `pland assignments get-or-create-chat` | POST | legacy | Get or create assignment chat |
| `pland assignments get-partial-invoices-for` | GET | legacy | Get partial invoices for assignment |
| `pland assignments get-user` | GET | legacy | Get user assignments |
| `pland assignments list` | GET | legacy | List assignments |
| `pland assignments realize-dynamic-positions` | POST | legacy | Realize dynamic positions |
| `pland assignments recheck-einvoice-preview` | POST | discovered | Check an assignment's invoice data against the e-invoice rules |
| `pland assignments set-end-date` | POST | legacy | Set assignment and jobs end date |
| `pland assignments update` | PATCH | legacy | Update assignment |
| `pland assignments update-many` | PATCH | legacy | Update multiple assignments |
| `pland assignments update-product-prices` | PATCH | legacy | Update product prices |
| `pland assignments view` | GET | legacy | Get assignment by ID |

## assistant

Paula, the AI chat assistant: chats, messages, approvals, seats, WhatsApp link.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland assistant add-seats` | POST | discovered | Give users a Paula assistant seat (books licences) |
| `pland assistant cancel-conversation` | POST | discovered | Stop what Paula is currently doing in a chat |
| `pland assistant confirm-compliance` | POST | discovered | Confirm the Paula assistant's compliance notice |
| `pland assistant create-conversation` | POST | discovered | Start a new chat with the Paula assistant |
| `pland assistant create-whatsapp-link` | POST | discovered | Create a link that connects WhatsApp with Paula |
| `pland assistant disconnect-whatsapp` | DELETE | discovered | Disconnect WhatsApp from the Paula assistant |
| `pland assistant get-conversation` | GET | discovered | Get a chat with the Paula assistant |
| `pland assistant get-quota` | GET | discovered | Show the Paula assistant's usage quota |
| `pland assistant get-seat-usage-history` | GET | discovered | Show Paula assistant usage per seat over a period |
| `pland assistant get-whatsapp-status` | GET | discovered | Show whether WhatsApp is connected to Paula |
| `pland assistant list-conversation-messages` | GET | discovered | List the messages of a Paula assistant chat |
| `pland assistant list-conversations` | GET | discovered | List the current user's chats with the Paula assistant |
| `pland assistant list-seat-usage-conversations` | GET | discovered | List the chats behind the Paula assistant usage |
| `pland assistant list-seats` | GET | discovered | List the Paula assistant seats and their users |
| `pland assistant list-suggestions` | GET | discovered | List the prompt suggestions for a new Paula chat |
| `pland assistant remove-seat` | DELETE | discovered | Remove a Paula assistant seat |
| `pland assistant request-seat` | POST | discovered | Ask the admins for a Paula assistant seat |
| `pland assistant request-tokens` | POST | discovered | Ask for more Paula tokens when the quota runs out |
| `pland assistant send-message` | POST | discovered | Send a message to Paula in a chat |
| `pland assistant submit-approval` | POST | discovered | Approve or reject an action Paula proposed in a chat |
| `pland assistant submit-message-feedback` | POST | discovered | Rate one of Paula's answers |
| `pland assistant submit-question-answer` | POST | discovered | Answer a question Paula asked in a chat |
| `pland assistant transcribe-voice` | POST | discovered | Transcribe a voice recording for a Paula chat |
| `pland assistant transcribe-voice-stream` | POST | discovered | Transcribe a voice recording as a stream |
| `pland assistant update-auto-approved-types` | POST | discovered | Turn auto-approval of a Paula action type on or off |
| `pland assistant update-conversation-connections` | PATCH | discovered | Set which Paula connectors are active in a chat |

## authentication

Login, SMS codes and password reset or change of a pland user.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland authentication create-auth-using-sms` | POST | legacy | SMS Authentication |
| `pland authentication create-change-password` | POST | legacy | Change Password |
| `pland authentication create-login` | POST | legacy | User Login |
| `pland authentication create-password` | POST | legacy | Reset Password Request |
| `pland authentication create-request-auth-code` | POST | legacy | Request SMS Authentication Code |
| `pland authentication create-set` | POST | legacy | Set New Password with Token |

## banking

Bank connections via finAPI (Bankanbindung): link accounts, refresh, import transactions.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland banking connect-bank` | POST | discovered | Start linking a bank account |
| `pland banking delete-all-integrations` | GET | discovered | Remove all bank connections of the company |
| `pland banking disconnect-bank-connection` | DELETE | discovered | Remove a bank connection |
| `pland banking list-bank-connections` | GET | discovered | List bank connections |
| `pland banking start-background-update` | GET | discovered | Start a background refresh of all bank connections |
| `pland banking sync-bank-connection-accounts` | POST | discovered | Refresh the accounts of a bank connection from the bank |
| `pland banking sync-fin-api-transactions` | GET | discovered | Import new bank transactions from finAPI |
| `pland banking update-bank-connection-accounts` | PATCH | discovered | Update the accounts of a bank connection |

## banking-transactions

Bank transactions (Kontoumsätze): list, match to invoices, ignore, senders.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland banking-transactions create` | POST | legacy | Create banking transaction |
| `pland banking-transactions delete` | DELETE | legacy | Delete banking transaction |
| `pland banking-transactions delete-many` | POST | legacy | Delete multiple transactions |
| `pland banking-transactions get-distinct-values` | GET | legacy | Get distinct values |
| `pland banking-transactions get-matching-invoices` | GET | legacy | Get matching invoices for transaction |
| `pland banking-transactions ignore` | POST | legacy | Ignore/unignore transactions |
| `pland banking-transactions list` | GET | legacy | List banking transactions |
| `pland banking-transactions list-senders` | GET | legacy | List transaction senders |
| `pland banking-transactions match-to-invoices` | POST | legacy | Match transaction to invoices |
| `pland banking-transactions unmatch` | POST | legacy | Unmatch transaction from invoices |

## billing

The company's own pland subscription: plans, payment methods, Paula usage, checkout.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland billing checkout-erp-upgrade` | POST | discovered | Start the checkout to book the ERP upgrade (paid) |
| `pland billing checkout-paula-plan` | POST | discovered | Start the checkout to book a Paula plan (paid) |
| `pland billing create-portal-session` | POST | discovered | Open a session in the pland subscription's billing portal |
| `pland billing get-usage` | GET | discovered | Show the company's Paula usage in the billing cycle |
| `pland billing list-payment-methods` | GET | discovered | List the payment methods of the pland subscription |
| `pland billing list-plans` | GET | discovered | List the bookable pland plans and the active ones |
| `pland billing refresh-plans` | POST | discovered | Reload the company's pland plans from the billing system |
| `pland billing set-paula-overage-limit` | PATCH | discovered | Set how much Paula usage beyond the plan is allowed (paid) |
| `pland billing track-plan-interest` | POST | discovered | Record interest in a pland plan (tracking only) |

## building-keys

Building keys (Schlüsselverwaltung) held for customer objects, and who holds each key.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland building-keys create` | POST | discovered | Create a building key |
| `pland building-keys delete` | DELETE | discovered | Delete a building key |
| `pland building-keys get` | GET | discovered | Get a building key |
| `pland building-keys get-last-number` | GET | discovered | Get the highest building key number |
| `pland building-keys list` | GET | discovered | List building keys |
| `pland building-keys update` | PATCH | discovered | Update a building key |

## calls

Phone calls Paula, the AI phone assistant, answered: list, read state, rating.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland calls count-new` | GET | discovered | Count unread Paula calls |
| `pland calls delete` | DELETE | discovered | Delete a phone call answered by Paula |
| `pland calls get` | GET | discovered | Get a phone call answered by Paula |
| `pland calls list` | GET | discovered | List the phone calls answered by Paula |
| `pland calls mark-all-as-read` | POST | discovered | Mark all Paula calls as read or unread |
| `pland calls mark-as-read` | POST | discovered | Mark Paula calls as read or unread |
| `pland calls rerate` | POST | discovered | Re-run the AI rating of the company's Paula calls |
| `pland calls submit-user-feedback` | POST | discovered | Rate how Paula handled a call |
| `pland calls update-contact` | POST | discovered | Change the contact a Paula call belongs to |

## chat-legacy

Old Stream chat channels: token, create, members, invite SMS; messages are in logbuch.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland chat-legacy add-channel-members` | POST | legacy | Add channel members |
| `pland chat-legacy create-channel` | POST | legacy | Create chat channel |
| `pland chat-legacy get-user-token` | GET | legacy | Get chat user token |
| `pland chat-legacy remove-channel-members` | POST | legacy | Remove channel members |
| `pland chat-legacy send-invite-sms` | POST | legacy | Send chat invite SMS |
| `pland chat-legacy update-channel` | POST | legacy | Update chat channel |

## client

Public customer portal routes (Kundenportal): accept offers, complaints, shared forms, signatures.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland client accept-offer` | GET | legacy | Accept offer |
| `pland client create-unauthorized-complain` | POST | legacy | Create complaint |
| `pland client create-unauthorized-task` | POST | legacy | Create task |
| `pland client decline-offer` | GET | legacy | Decline offer |
| `pland client get-company-info-unauthorized` | GET | legacy | Get company info |
| `pland client get-credit` | GET | legacy | Get credit document |
| `pland client get-form` | GET | discovered | Get a shared form by its public link token |
| `pland client get-form-template` | GET | discovered | Get a form template for public filling by a customer |
| `pland client get-invoice` | GET | legacy | Get invoice document |
| `pland client get-object-documentation` | GET | legacy | Get object documentation |
| `pland client get-offer` | GET | legacy | Get offer document |
| `pland client get-sign-request` | GET | discovered | Get a signature request by its public link token |
| `pland client get-task-types` | GET | discovered | List task types offered on the public customer request form |
| `pland client list-form-templates` | GET | discovered | List form templates a customer can fill for an object |
| `pland client preview-form` | POST | discovered | Preview a publicly shared form with the given answers |
| `pland client start-form` | POST | discovered | Start a new form from a template via the public link |
| `pland client submit-form` | POST | discovered | Submit a publicly shared form |
| `pland client submit-signature` | POST | discovered | Sign a form document via the public signature link |
| `pland client upload-documents` | POST | legacy | Upload documents |
| `pland client upload-form-documents` | POST | discovered | Upload documents to a shared form |
| `pland client upload-signature` | POST | discovered | Upload a signature image via the public signature link |
| `pland client upload-to-complaint` | POST | legacy | Upload complaint image |

## company

Company data (Firmendaten), logo, email settings and number ranges (Nummernkreise).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland company accept-number-range-suggestion` | POST | discovered | Accept the suggested format of a number range |
| `pland company consent-to-bank-integration` | POST | legacy | Consent to bank integration |
| `pland company decline-number-range-suggestion` | POST | discovered | Decline the suggested format of a number range |
| `pland company disable-custom-email-settings` | POST | legacy | Disable custom email settings |
| `pland company discard-scheduled-number-range` | DELETE | discovered | Discard the scheduled change of a number range |
| `pland company get-info` | GET | legacy | Get company information |
| `pland company list-number-ranges` | GET | discovered | List the company's number ranges |
| `pland company preview-number-range` | POST | discovered | Preview the numbers a number range format produces |
| `pland company save-active-number-range` | PUT | discovered | Change the active format of a number range |
| `pland company save-scheduled-number-range` | PUT | discovered | Schedule a change of a number range |
| `pland company set-custom-email-settings` | POST | legacy | Set custom email settings |
| `pland company set-info` | PATCH | legacy | Set company info |
| `pland company set-logo` | POST | legacy | Set company logo |

## contacts

Contacts (Ansprechpartner) of customers, objects and jobs, and contact groups.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland contacts create` | POST | legacy | Create contact |
| `pland contacts create-group` | POST | discovered | Create a contact group |
| `pland contacts delete` | DELETE | legacy | Delete contact |
| `pland contacts get` | GET | legacy | Get contact |
| `pland contacts get-distinct-values` | GET | legacy | Get distinct values |
| `pland contacts get-group` | GET | discovered | Get a contact group |
| `pland contacts list` | GET | legacy | List contacts |
| `pland contacts list-for-object` | GET | legacy | List contacts for object |
| `pland contacts list-job` | GET | legacy | List job contacts |
| `pland contacts update` | PATCH | legacy | Update contact |
| `pland contacts update-many` | PATCH | legacy | Batch update contacts |

## credit

Credit notes (Gutschriften): create, PDF, XRechnung and ZUGFeRD, send.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland credit add-documents-to` | POST | legacy | Add documents to credit note |
| `pland credit attach-documents-to` | POST | legacy | Attach documents to credit note |
| `pland credit calculate-letter-price` | POST | discovered | Calculate the cost of sending credit notes as letters |
| `pland credit create` | POST | legacy | Create credit note |
| `pland credit create-preview` | POST | legacy | Create credit note preview |
| `pland credit delete` | DELETE | legacy | Delete credit note |
| `pland credit download-einvoice-report` | GET | discovered | Download the e-invoice validation report of a credit note |
| `pland credit duplicate` | POST | legacy | Duplicate credit note |
| `pland credit generate-combined-pdf` | POST | legacy | Generate combined credit PDF |
| `pland credit generate-pdf` | POST | legacy | Generate credit note PDF |
| `pland credit generate-xinvoice` | POST | discovered | Generate XRechnung XML for credit notes |
| `pland credit generate-zip` | POST | legacy | Generate credit ZIP archive |
| `pland credit generate-zugferd-pdf` | POST | discovered | Generate ZUGFeRD PDFs for credit notes |
| `pland credit get` | GET | legacy | Get credit note |
| `pland credit get-count` | GET | legacy | Get credit count |
| `pland credit get-distinct-values` | GET | legacy | Get distinct field values |
| `pland credit get-last-number` | GET | legacy | Get last credit number |
| `pland credit get-or-create-chat` | POST | legacy | Get or create credit note chat |
| `pland credit get-pdf-url` | POST | discovered | Get a download URL for the PDF of a credit note |
| `pland credit list` | GET | legacy | List credit notes |
| `pland credit list-referenced-faktura-documents-from` | GET | legacy | List referenced faktura documents |
| `pland credit send` | POST | legacy | Send credit notes |
| `pland credit send-letters` | POST | discovered | Send credit notes as physical letters |
| `pland credit send-with-xrechnung` | POST | discovered | Send credit notes by email with XRechnung attachments |
| `pland credit send-with-zugferd` | POST | discovered | Send credit notes by email as ZUGFeRD PDFs |
| `pland credit set-fixed` | POST | legacy | Set credit notes to fixed |
| `pland credit update` | PATCH | legacy | Update credit note |

## custom-fields

Custom field definitions (Zusatzfelder) for records.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland custom-fields count` | GET | discovered | Count custom field definitions |
| `pland custom-fields create` | POST | discovered | Create a custom field |
| `pland custom-fields delete` | DELETE | discovered | Delete a custom field |
| `pland custom-fields get` | GET | discovered | Get a custom field |
| `pland custom-fields get-distinct-values` | GET | discovered | Distinct values for a custom field |
| `pland custom-fields list` | GET | discovered | List custom field definitions |

## customer-objects

Customer objects (Objekte; API path objects): the sites served, with material, managers, tags.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland customer-objects add-material` | POST | legacy | Add material to object |
| `pland customer-objects change-material-budget` | PATCH | legacy | Change material budget |
| `pland customer-objects count` | GET | legacy | Count customer objects |
| `pland customer-objects create` | POST | documented | Create customer object |
| `pland customer-objects delete` | DELETE | legacy | Delete customer object |
| `pland customer-objects ensure-location` | POST | discovered | Geocode a customer object if needed |
| `pland customer-objects get` | GET | documented | Get customer object by ID |
| `pland customer-objects get-assigned-managers` | GET | legacy | Get assigned object managers |
| `pland customer-objects get-available-tags` | GET | legacy | Get available object tags |
| `pland customer-objects get-basic-assignments-of` | GET | legacy | Get object assignments for time tracking |
| `pland customer-objects get-by-number` | GET | documented | Get customer object by number |
| `pland customer-objects get-distinct-values` | GET | discovered | Distinct values for a customer object field |
| `pland customer-objects get-last-number` | GET | documented | Get last object number |
| `pland customer-objects list` | GET | documented | List customer objects |
| `pland customer-objects list-active-users-on` | GET | legacy | List active users on object |
| `pland customer-objects list-by` | GET | legacy | List objects by customer |
| `pland customer-objects list-by-location` | GET | legacy | List customer objects by location |
| `pland customer-objects list-material` | GET | legacy | List object material |
| `pland customer-objects remove-article-from-all` | POST | discovered | Remove an article from the material lists of customer objects |
| `pland customer-objects remove-material` | DELETE | legacy | Remove material from object |
| `pland customer-objects set-end-date-for-and-assignments` | POST | legacy | Set end date for object and assignments |
| `pland customer-objects set-location` | POST | legacy | Set object location |
| `pland customer-objects update` | PATCH | documented | Update customer object |

## customers

Customers (Kunden): master data, end date, documentation.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland customers count` | GET | legacy | Count customers |
| `pland customers create` | POST | documented | Create customer |
| `pland customers delete` | DELETE | legacy | Delete customer |
| `pland customers get` | GET | documented | Get customer |
| `pland customers get-distinct-values` | GET | legacy | Get distinct values |
| `pland customers get-documentation` | GET | legacy | Get customer documentation |
| `pland customers get-last-number` | GET | documented | Get last customer number |
| `pland customers get-or-create-chat` | POST | legacy | Get/create customer chat |
| `pland customers list` | GET | documented | List customers |
| `pland customers set-end-date` | POST | legacy | Set customer end date |
| `pland customers update` | PATCH | documented | Update customer |
| `pland customers update-many` | PATCH | documented | Batch update customers |

## demo

pland demo companies and sample data; writes sample records into the company.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland demo activate-data` | POST | discovered | Fill the current company with pland's demo data |
| `pland demo create-company` | POST | discovered | Create a pland demo company |

## documents

Documents (Dokumente) of records: upload, search, tags, automatic analysis.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland documents analyze` | POST | discovered | Analyze a document automatically |
| `pland documents copy-chat-attachment-to` | POST | discovered | Save a chat attachment as a document of a record |
| `pland documents create` | POST | documented | Upload document(s) |
| `pland documents create-with-url` | POST | documented | Create document from URL |
| `pland documents delete` | DELETE | documented | Delete document |
| `pland documents exists` | GET | legacy | Check document existence |
| `pland documents get` | GET | documented | Get document by ID |
| `pland documents get-for-entity` | GET | documented | Get documents for an entity |
| `pland documents get-tags` | GET | documented | Get document tags |
| `pland documents list-by-ids` | GET | documented | List documents by IDs |
| `pland documents search` | GET | discovered | Search documents by text |
| `pland documents update` | PATCH | documented | Update document |

## email-accounts

Connected email accounts: connect, signatures, writing style, sharing.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland email-accounts connect` | POST | discovered | Start connecting a new email account |
| `pland email-accounts delete` | DELETE | discovered | Disconnect an email account |
| `pland email-accounts delete-signature` | DELETE | discovered | Delete a signature of an email account |
| `pland email-accounts generate-style` | POST | discovered | Regenerate the writing style of an email account |
| `pland email-accounts get` | GET | discovered | List connected email accounts |
| `pland email-accounts retrigger-signature` | POST | discovered | Re-extract the email signature of an account |
| `pland email-accounts update-settings` | PUT | discovered | Update sharing and Paula settings of an email account |
| `pland email-accounts update-signature` | PUT | discovered | Create or update a signature of an email account |
| `pland email-accounts update-signature-default` | PUT | discovered | Set the default signature of an email account for users |
| `pland email-accounts update-style` | PATCH | discovered | Update the writing style guide of an email account |

## emails

Emails of connected mailboxes: read, threads, send, reply, Paula drafts, attachments.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland emails count-new` | GET | discovered | Count new emails |
| `pland emails delete` | DELETE | discovered | Delete an email |
| `pland emails delete-many` | POST | discovered | Delete several emails |
| `pland emails download-attachment` | GET | discovered | Download an email attachment |
| `pland emails generate-draft` | POST | discovered | Generate an email draft with Paula |
| `pland emails get` | GET | discovered | Get an email |
| `pland emails get-folder-counts` | GET | discovered | Get email counts per folder |
| `pland emails get-inline-attachment` | GET | discovered | Get an inline image of an email |
| `pland emails get-remote-image` | GET | discovered | Load a remote image of an email through the server |
| `pland emails get-threads` | GET | discovered | List email threads |
| `pland emails link-attachment` | POST | discovered | Link an email attachment to a record |
| `pland emails list` | GET | discovered | List emails |
| `pland emails mark-as-read` | PATCH | discovered | Mark an email as read or unread |
| `pland emails permanently-delete` | DELETE | discovered | Delete an email permanently |
| `pland emails restore` | POST | discovered | Restore a deleted email |
| `pland emails send-new` | POST | discovered | Send a new email |
| `pland emails send-reply` | POST | discovered | Send a reply to an email |
| `pland emails set-archived` | PATCH | discovered | Archive or unarchive an email |
| `pland emails set-important` | PATCH | discovered | Mark an email as important or not |
| `pland emails sync-draft-to-mailbox` | POST | discovered | Copy an email draft to the mailbox |
| `pland emails trigger-sync` | POST | discovered | Sync the mailboxes now |
| `pland emails update-contact` | POST | discovered | Assign the sender of an email to a contact |
| `pland emails update-many` | PATCH | discovered | Update several emails at once |

## entity-memory

Rules Paula remembers per entity type.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland entity-memory create-rule` | POST | discovered | Add a remembered rule for the assistant |
| `pland entity-memory delete-rule` | DELETE | discovered | Delete a remembered assistant rule |
| `pland entity-memory list-rules` | GET | discovered | List the assistant's remembered rules for an entity type |
| `pland entity-memory update-rule` | PATCH | discovered | Change the text of a remembered assistant rule |

## equipment

Equipment (Geräte, Maschinen): master data and chat.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland equipment create` | POST | documented | Create equipment |
| `pland equipment delete` | DELETE | legacy | Delete equipment |
| `pland equipment get` | GET | documented | Get equipment |
| `pland equipment get-distinct-values` | GET | legacy | Get distinct values |
| `pland equipment get-or-create-chat` | POST | legacy | Get/create equipment chat |
| `pland equipment list` | GET | documented | List equipment |
| `pland equipment update` | PATCH | documented | Update equipment |
| `pland equipment update-many` | PATCH | documented | Batch update equipment |

## equipment-types

Equipment types (Gerätetypen).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland equipment-types create` | POST | legacy | Create equipment type |
| `pland equipment-types delete` | DELETE | legacy | Delete equipment type |
| `pland equipment-types get` | GET | legacy | Get equipment type |
| `pland equipment-types get-distinct-values` | GET | legacy | Get distinct values |
| `pland equipment-types list` | GET | legacy | List equipment types |
| `pland equipment-types update` | PATCH | legacy | Update equipment type |

## export-configs

Payroll export configurations (e.g. DATEV Lohn): how salary data is exported.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland export-configs create` | POST | discovered | Create a payroll export configuration |
| `pland export-configs delete` | DELETE | discovered | Delete a payroll export configuration |
| `pland export-configs get` | GET | discovered | Get a payroll export configuration |
| `pland export-configs list` | GET | discovered | List payroll export configurations |
| `pland export-configs update` | PATCH | discovered | Update a payroll export configuration |

## exports

Background exports (Exportliste), e.g. invoice ZIPs and payroll exports: state, accept, cancel.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland exports accept` | POST | discovered | Accept an export |
| `pland exports cancel` | POST | discovered | Cancel a running export |
| `pland exports delete` | DELETE | discovered | Delete an export |
| `pland exports get` | GET | discovered | Get an export |
| `pland exports list` | GET | discovered | List exports |

## forms

Forms and form templates (Formulare, Checklisten): fill, sign, share, PDF.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland forms apply-prefill-deviation` | POST | discovered | Apply a changed prefilled value of a form to its source record |
| `pland forms change-signature-address` | POST | discovered | Change the email address of a form signer |
| `pland forms copy-system-template` | POST | discovered | Copy a ready-made form template |
| `pland forms create-from-template` | POST | discovered | Create a form from a form template |
| `pland forms create-template` | POST | discovered | Create a form template |
| `pland forms delete` | DELETE | discovered | Delete a form |
| `pland forms delete-many` | POST | discovered | Delete several forms |
| `pland forms delete-many-templates` | POST | discovered | Delete several form templates |
| `pland forms delete-template` | DELETE | discovered | Delete a form template |
| `pland forms duplicate-template` | POST | discovered | Duplicate a form template |
| `pland forms generate-from-template` | POST | discovered | Generate forms from a form template |
| `pland forms generate-pdf` | POST | discovered | Generate the PDF of a form |
| `pland forms get` | GET | discovered | Get a form |
| `pland forms get-fill-link` | GET | discovered | Get the link for filling a form |
| `pland forms get-signature-link` | GET | discovered | Get the signature link of a form signer |
| `pland forms get-template` | GET | discovered | Get a form template |
| `pland forms get-template-legacy-pdf-blocks` | GET | discovered | Convert a legacy PDF layout of a form template |
| `pland forms list` | GET | discovered | List forms |
| `pland forms list-system-templates` | GET | discovered | List pland's ready-made form templates |
| `pland forms list-templates` | GET | discovered | List form templates |
| `pland forms resend-signature` | POST | discovered | Resend a signature request |
| `pland forms revoke-share-link` | DELETE | discovered | Revoke the share link of a form |
| `pland forms revoke-signature` | POST | discovered | Revoke a signature request |
| `pland forms save-answers` | POST | discovered | Save the answers of a form |
| `pland forms send-pdf-by-email` | POST | discovered | Email the PDF of a form |
| `pland forms send-share-link-by-email` | POST | discovered | Email the share link of a form |
| `pland forms sign-in-person` | POST | discovered | Sign a form in person |
| `pland forms unprocess` | POST | discovered | Reopen a processed form |
| `pland forms update` | PATCH | discovered | Update a form |
| `pland forms update-signer` | PATCH | discovered | Update a form signer |
| `pland forms update-status` | POST | discovered | Change the status of a form |
| `pland forms update-template` | PATCH | discovered | Update a form template |

## history

Change history of an invoicing document (invoice, credit note, offer).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland history get-faktura-document` | GET | discovered | Get the history of an invoicing document |

## holiday

Public holidays (Feiertage): list, import, edit.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland holiday create` | POST | legacy | Create holiday |
| `pland holiday delete` | DELETE | legacy | Delete holiday |
| `pland holiday import` | POST | legacy | Import holidays |
| `pland holiday list` | GET | legacy | List holidays |
| `pland holiday update` | PATCH | legacy | Update holiday |

## implementation

Onboarding progress (Einführung) of all users: invited, logged in, assigned to jobs.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland implementation get-progress` | GET | legacy | Get user implementation progress |

## invoice

Invoices (Rechnungen): create, finalize, PDF, send, cancel, e-invoice (XRechnung, ZUGFeRD) configurations.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland invoice add-documents-to` | POST | discovered | Add existing documents to an invoice |
| `pland invoice archive-template` | POST | discovered | Archive an invoice template |
| `pland invoice attach-documents-to` | POST | discovered | Attach documents to an invoice |
| `pland invoice calculate-letter-price` | POST | discovered | Calculate the cost of sending invoices as letters |
| `pland invoice check-template-einvoice` | POST | discovered | Check which records lack e-invoice values for an invoice template |
| `pland invoice copy-einvoice-config` | POST | discovered | Copy an e-invoice configuration |
| `pland invoice copy-template` | POST | discovered | Copy an invoice template |
| `pland invoice count` | GET | legacy | Count invoices |
| `pland invoice create` | POST | legacy | Create invoice |
| `pland invoice create-correction` | POST | discovered | Create a correction for an invoice |
| `pland invoice create-einvoice-config` | POST | discovered | Create an e-invoice configuration |
| `pland invoice delete` | DELETE | legacy | Delete invoice |
| `pland invoice delete-einvoice-config` | DELETE | discovered | Delete an unused e-invoice configuration |
| `pland invoice delete-many` | POST | discovered | Delete several invoices |
| `pland invoice download-einvoice-report` | GET | discovered | Download the e-invoice validation report of an invoice |
| `pland invoice duplicate` | POST | discovered | Duplicate several invoices |
| `pland invoice export` | POST | legacy | Export invoices |
| `pland invoice generate-combined-pdf` | POST | discovered | Generate one PDF that contains several invoices |
| `pland invoice generate-multiple-zugferd-pdfs` | POST | legacy | Generate ZUGFeRD PDFs for multiple invoices |
| `pland invoice generate-preview` | POST | discovered | Render a draft invoice as a PDF preview |
| `pland invoice generate-remaining-payments` | POST | legacy | Generate remaining payments for invoices |
| `pland invoice generate-single-zugferd-pdf` | POST | legacy | Generate ZUGFeRD PDF for invoice |
| `pland invoice generate-xinvoice-xml` | POST | legacy | Generate XRechnung XML for invoice |
| `pland invoice generate-zip-async` | POST | discovered | Export invoices as a ZIP archive in the background |
| `pland invoice get` | GET | legacy | Get invoice by ID |
| `pland invoice get-correction-draft` | GET | discovered | Get a draft correction for an invoice |
| `pland invoice get-dashboard-data` | POST | legacy | Get invoice dashboard data |
| `pland invoice get-distinct-values` | GET | legacy | Get distinct field values |
| `pland invoice get-einvoice-config` | GET | discovered | Get an e-invoice configuration |
| `pland invoice get-einvoice-field-catalog` | GET | discovered | List the fields an e-invoice configuration can set |
| `pland invoice get-einvoice-mandatory-fields` | GET | discovered | List the mandatory e-invoice fields for a format |
| `pland invoice get-last-number` | GET | legacy | Get last invoice number |
| `pland invoice get-missing-einvoice-values` | GET | discovered | List the values an invoice lacks for a valid e-invoice |
| `pland invoice get-pdf-url` | POST | discovered | Get a download URL for the PDF of an invoice |
| `pland invoice get-referenced-faktura-documents` | GET | discovered | Get referenced documents for invoice |
| `pland invoice get-template-usage` | GET | discovered | Show where an invoice template is used |
| `pland invoice get-transactions` | GET | legacy | Get matching transactions for invoice |
| `pland invoice link-to-credit` | POST | legacy | Link invoice to credit |
| `pland invoice link-to-reminder` | POST | legacy | Link invoice to reminder |
| `pland invoice list` | GET | legacy | List invoices |
| `pland invoice list-einvoice-configs` | GET | discovered | List e-invoice configurations |
| `pland invoice list-einvoice-field-sources` | GET | discovered | List where the value of an e-invoice field can come from |
| `pland invoice recheck-einvoice` | POST | discovered | Re-run the e-invoice check of an invoice |
| `pland invoice save-template-einvoice-check-value` | POST | discovered | Fill in a missing e-invoice value found by the template check |
| `pland invoice send` | POST | discovered | Send invoices by email |
| `pland invoice send-async` | POST | discovered | Send invoices by email in the background |
| `pland invoice send-letters` | POST | discovered | Send invoices as physical letters |
| `pland invoice send-with-xrechnung` | POST | legacy | Send invoices with XRechnung attachments |
| `pland invoice send-with-zugferd` | POST | legacy | Send invoices with ZUGFeRD attachments |
| `pland invoice set-canceled` | POST | legacy | Cancel invoices |
| `pland invoice set-fixed` | POST | legacy | Set invoices to fixed status |
| `pland invoice set-fixed-async` | POST | discovered | Finalize invoices in the background |
| `pland invoice update` | PATCH | legacy | Update invoice |
| `pland invoice update-einvoice-config` | PATCH | discovered | Rename or change an e-invoice configuration |

## invoice-reminder-templates

Templates for payment reminders (Mahnvorlagen).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland invoice-reminder-templates create` | POST | legacy | Create invoice reminder template |
| `pland invoice-reminder-templates delete` | DELETE | legacy | Delete invoice reminder template |
| `pland invoice-reminder-templates get` | GET | legacy | Get invoice reminder template |
| `pland invoice-reminder-templates get-distinct-values` | GET | legacy | Get distinct field values |
| `pland invoice-reminder-templates list` | GET | legacy | List invoice reminder templates |
| `pland invoice-reminder-templates update` | PATCH | legacy | Update invoice reminder template |

## invoice-reminders

Payment reminders (Mahnungen): create from invoices, PDF, send.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland invoice-reminders add-documents-to` | POST | legacy | Add documents to reminder |
| `pland invoice-reminders attach-documents-to` | POST | legacy | Attach documents to reminder |
| `pland invoice-reminders calculate-letter-price` | POST | discovered | Calculate the cost of sending invoice reminders as letters |
| `pland invoice-reminders create` | POST | legacy | Create invoice reminder |
| `pland invoice-reminders create-from` | POST | legacy | Create reminders from invoices |
| `pland invoice-reminders create-preview` | POST | legacy | Create reminder preview |
| `pland invoice-reminders delete` | DELETE | legacy | Delete invoice reminder |
| `pland invoice-reminders generate-combined-pdf` | POST | legacy | Generate combined PDF for reminders |
| `pland invoice-reminders generate-pdf` | POST | legacy | Generate reminder PDF |
| `pland invoice-reminders get` | GET | legacy | Get invoice reminder |
| `pland invoice-reminders get-distinct-values` | GET | legacy | Get distinct field values for invoice reminders |
| `pland invoice-reminders get-or-create-chat` | POST | legacy | Get or create reminder chat |
| `pland invoice-reminders get-pdf-url` | POST | discovered | Get a download URL for the PDF of an invoice reminder |
| `pland invoice-reminders list` | GET | legacy | List invoice reminders |
| `pland invoice-reminders list-referenced-faktura-documents-for` | GET | legacy | List referenced documents |
| `pland invoice-reminders send` | POST | legacy | Send reminders via email |
| `pland invoice-reminders send-letters` | POST | discovered | Send invoice reminders as physical letters |
| `pland invoice-reminders update` | PATCH | legacy | Update invoice reminder |

## invoice-storno

Cancellation invoices (Stornorechnungen; API path stornos): PDF, XRechnung and ZUGFeRD, send.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland invoice-storno calculate-letter-price` | POST | discovered | Calculate the cost of sending cancellation invoices as letters |
| `pland invoice-storno count` | GET | discovered | Count storno documents |
| `pland invoice-storno create-add-documents` | POST | legacy | Add new documents to storno |
| `pland invoice-storno create-attach-documents` | POST | legacy | Attach documents to storno |
| `pland invoice-storno create-pdf` | POST | legacy | Generate combined PDF for multiple storno documents |
| `pland invoice-storno create-pdf-by-id` | POST | legacy | Generate PDF for specific storno document |
| `pland invoice-storno create-preview` | POST | legacy | Create preview of storno document |
| `pland invoice-storno create-send` | POST | legacy | Send storno documents via email |
| `pland invoice-storno delete` | DELETE | legacy | Delete storno document |
| `pland invoice-storno download-einvoice-report` | GET | discovered | Download the e-invoice validation report of a cancellation invoice |
| `pland invoice-storno generate-xinvoice` | POST | discovered | Generate XRechnung XML for cancellation invoices |
| `pland invoice-storno generate-zip` | POST | discovered | Download several cancellation invoices as a ZIP archive |
| `pland invoice-storno generate-zugferd-pdf` | POST | discovered | Generate ZUGFeRD PDFs for cancellation invoices |
| `pland invoice-storno get` | GET | legacy | Get storno document details |
| `pland invoice-storno get-distinct-values` | GET | discovered | Distinct values for a storno field |
| `pland invoice-storno get-pdf-url` | POST | discovered | Get a download URL for the PDF of a cancellation invoice |
| `pland invoice-storno get-referenced-faktura-documents` | GET | legacy | Get referenced documents for storno |
| `pland invoice-storno list` | GET | discovered | List storno documents |
| `pland invoice-storno send-letters` | POST | discovered | Send cancellation invoices as physical letters |
| `pland invoice-storno send-with-xrechnung` | POST | discovered | Send cancellation invoices by email with XRechnung attachments |
| `pland invoice-storno send-with-zugferd` | POST | discovered | Send cancellation invoices by email as ZUGFeRD PDFs |
| `pland invoice-storno update` | PATCH | legacy | Update storno document |

## invoice-templates

Invoice templates (Rechnungsvorlagen).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland invoice-templates create` | POST | legacy | Create invoice template |
| `pland invoice-templates delete` | DELETE | legacy | Delete invoice template |
| `pland invoice-templates get` | GET | legacy | Get invoice template |
| `pland invoice-templates get-distinct-values` | GET | legacy | Get distinct field values |
| `pland invoice-templates list` | GET | legacy | List invoice templates |
| `pland invoice-templates update` | PATCH | legacy | Update invoice template |

## jobs

Jobs (Einsätze): scheduled work per employee and object, calendar, open jobs, target times.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland jobs calculate-target-times-and-allowed-times-for-user-ids` | POST | legacy | Calculate user target and allowed times |
| `pland jobs change-accepted-status` | PATCH | legacy | Change job accepted status |
| `pland jobs check-user-capacity` | POST | legacy | Check user job capacity |
| `pland jobs create` | POST | legacy | Create a job |
| `pland jobs delete` | DELETE | legacy | Delete a job |
| `pland jobs get-contract-time` | POST | discovered | Get the contractual working time of employees |
| `pland jobs get-notification-mute` | GET | discovered | Check whether job notifications are paused |
| `pland jobs get-open` | GET | documented | Get open jobs |
| `pland jobs get-overview` | GET | discovered | Get the job overview of a day |
| `pland jobs get-status-list-for` | GET | legacy | Get job status list |
| `pland jobs get-status-list-for-object` | GET | legacy | Get job status list for object |
| `pland jobs get-time-tracking-for` | GET | legacy | Get time tracking entries for a job |
| `pland jobs in-time-frame` | POST | documented | Get jobs in a specific time frame |
| `pland jobs list` | GET | legacy | List all jobs |
| `pland jobs list-by-assignment` | GET | legacy | List jobs by assignment |
| `pland jobs list-for-object` | GET | legacy | List jobs for object |
| `pland jobs list-for-user` | GET | legacy | List jobs for user |
| `pland jobs load-calendar-data` | POST | legacy | Load calendar data |
| `pland jobs load-resources-and-calendar-data` | POST | legacy | Load resources and calendar data |
| `pland jobs mark-as-started` | POST | legacy | Mark job as started |
| `pland jobs patch` | PATCH | documented | Update a job |
| `pland jobs patch-old` | PATCH | legacy | Update a job (legacy) |
| `pland jobs set-notification-mute` | PUT | discovered | Pause or resume job notifications |
| `pland jobs view` | GET | legacy | Get job by ID |

## leave-notices

Leave notices: tell employees about remaining vacation and when it expires (Urlaubsverfall).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland leave-notices acknowledge` | POST | discovered | Acknowledge a leave notice as the employee |
| `pland leave-notices get-document` | GET | discovered | Download a leave notice as PDF |
| `pland leave-notices get-overview` | GET | discovered | List the leave notices of all employees |
| `pland leave-notices mark-opened` | POST | discovered | Mark a leave notice as opened |
| `pland leave-notices record-letter` | POST | discovered | Record that a leave notice was handed over as a letter |
| `pland leave-notices send` | POST | discovered | Send leave notices to employees |

## logbuch

Logbuch, the record chat: messages, notes, threads, pins, subscribers.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland logbuch delete-message` | DELETE | legacy | Delete a message |
| `pland logbuch get-users-with-access-to-chat` | GET | legacy | Get users with access to a chat |
| `pland logbuch list-for-chat` | GET | legacy | List messages for chat |
| `pland logbuch list-removable-chat-channel-members` | GET | discovered | List members that can be removed from a chat channel |
| `pland logbuch mark-messages-as-read` | POST | legacy | Mark messages as read |
| `pland logbuch patch-message` | PATCH | legacy | Update a message |
| `pland logbuch pin-message` | POST | legacy | Pin or unpin a message |
| `pland logbuch send-chat-message` | POST | documented | Send a chat message |
| `pland logbuch send-note-message` | POST | documented | Send a note message |
| `pland logbuch send-thread-message` | POST | legacy | Send a thread message |
| `pland logbuch subscribe-users-to-chat` | POST | legacy | Subscribe users to a chat |
| `pland logbuch sync-chat-channel` | POST | discovered | Sync a chat channel |
| `pland logbuch unsubscribe-users-from-chat` | POST | legacy | Unsubscribe users from a chat |
| `pland logbuch view-chat` | GET | legacy | View chat details |

## maps

Route maps: best order of stops, resolve points, render a map.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland maps get-route` | POST | discovered | Render a map of a route |
| `pland maps optimize-route` | POST | discovered | Find the best order of stops for a route |
| `pland maps resolve-route` | POST | discovered | Resolve the points of a route |

## material-orders

Material orders (Materialbestellungen; API path orders): items, budget, PDF, finish.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland material-orders change-budget` | PATCH | legacy | Change order items budget or adds article if missing |
| `pland material-orders count` | GET | legacy | Count orders |
| `pland material-orders count-new` | GET | legacy | Count new orders |
| `pland material-orders delete` | DELETE | legacy | Delete order |
| `pland material-orders get` | GET | documented | Get order by ID |
| `pland material-orders get-distinct-values` | GET | legacy | Get distinct values for orders |
| `pland material-orders get-or-create-chat` | POST | legacy | Get/create material order chat |
| `pland material-orders get-pdf` | GET | legacy | Generate order PDF |
| `pland material-orders list` | GET | documented | List all orders |
| `pland material-orders remove-item` | DELETE | legacy | Remove order item |
| `pland material-orders set-finished` | PATCH | discovered | Mark a material order as finished |
| `pland material-orders update` | PATCH | documented | Update order |

## notifications

In-app notifications (Benachrichtigungen) of the current user: list, count, read state.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland notifications all-entities-count` | GET | legacy | Count all entity types |
| `pland notifications count-user` | GET | legacy | Count new notifications |
| `pland notifications get-all` | GET | legacy | Get all notifications |
| `pland notifications mark-as-checked` | POST | legacy | Mark notification as checked |
| `pland notifications mark-as-read` | POST | legacy | Mark notification as read |
| `pland notifications mark-as-un-read` | POST | legacy | Mark notification as unread |

## nps

pland's own NPS survey: answer or skip.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland nps skip-survey` | POST | discovered | Record that the user skipped pland's NPS survey |
| `pland nps submit-score` | POST | discovered | Submit an answer to pland's NPS survey |

## offers

Offers (Angebote): create, PDF, send, accept or decline, link to assignments and invoices.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland offers add-documents-to` | POST | legacy | Add documents |
| `pland offers attach-documents-to` | POST | legacy | Attach documents |
| `pland offers calculate-letter-price` | POST | legacy | Calculate letter price |
| `pland offers count` | GET | legacy | Count offers |
| `pland offers create` | POST | legacy | Create offer |
| `pland offers create-preview` | POST | legacy | Create offer preview |
| `pland offers delete` | DELETE | legacy | Delete offer |
| `pland offers duplicate` | POST | legacy | Duplicate offers |
| `pland offers generate-assignment-confirmations` | POST | legacy | Generate assignment confirmations |
| `pland offers generate-combined-pdf` | POST | legacy | Generate combined offers PDF |
| `pland offers generate-pdf` | POST | legacy | Generate offer PDF |
| `pland offers generate-zip` | POST | legacy | Generate offers ZIP |
| `pland offers get` | GET | legacy | Get offer by ID |
| `pland offers get-distinct-values` | GET | legacy | Get distinct field values |
| `pland offers get-last-number` | GET | legacy | Get last offer number |
| `pland offers get-or-create-chat` | POST | legacy | Get/create offer chat |
| `pland offers get-partial-invoices-for` | GET | legacy | Get partial invoices |
| `pland offers get-pdf-url` | POST | discovered | Get a download URL for the PDF of an offer |
| `pland offers get-template` | GET | discovered | Get an offer template |
| `pland offers link-to-assignment` | POST | legacy | Link offer to assignment |
| `pland offers link-to-invoice` | POST | legacy | Link offer to invoice |
| `pland offers list` | GET | legacy | List offers |
| `pland offers list-referenced-faktura-documents-for` | GET | legacy | List related documents |
| `pland offers list-templates` | GET | discovered | List offer templates |
| `pland offers send` | POST | legacy | Send offers |
| `pland offers send-letters` | POST | legacy | Send offer letters |
| `pland offers set-fixed` | POST | legacy | Set offers to fixed/open |
| `pland offers set-to-accepted` | POST | legacy | Set offers to accepted |
| `pland offers set-to-declined` | POST | legacy | Set offers to declined |
| `pland offers update` | PATCH | legacy | Update offer |

## paula

Paula phone assistant setup: agents, workflows, opening hours, connectors.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland paula create-connector` | POST | discovered | Add a connector that gives Paula access to an external service |
| `pland paula create-opening-hours` | POST | discovered | Create opening hours for the Paula phone assistant |
| `pland paula create-workflow` | POST | discovered | Create a workflow that Paula follows on its own |
| `pland paula delete-connector` | DELETE | discovered | Delete a Paula connector |
| `pland paula get-connector` | GET | discovered | Get a Paula connector |
| `pland paula get-opening-hours` | GET | discovered | Get opening hours of the Paula phone assistant |
| `pland paula get-workflow` | GET | discovered | Get a workflow of the Paula phone assistant |
| `pland paula list-agents` | GET | discovered | List the company's Paula phone agents |
| `pland paula list-connector-catalog` | GET | discovered | List the connectors that can be set up for Paula |
| `pland paula list-connectors` | GET | discovered | List the connectors Paula can use |
| `pland paula list-opening-hours` | GET | discovered | List the opening hours of the Paula phone assistant |
| `pland paula list-workflows` | GET | discovered | List the workflows of the Paula phone assistant |
| `pland paula refresh-connector` | POST | discovered | Reload a connector's tools from the external service |
| `pland paula start-connector-oauth` | POST | discovered | Start the OAuth login for a Paula connector |
| `pland paula toggle-agent-consent` | PATCH | discovered | Turn the caller consent notice of a Paula agent on or off |
| `pland paula update-agent` | PATCH | discovered | Update a Paula phone agent's instructions or billing type |
| `pland paula update-connector` | PATCH | discovered | Update a Paula connector's tools and sharing |
| `pland paula update-opening-hours` | PATCH | discovered | Update opening hours of the Paula phone assistant |
| `pland paula update-workflow` | PATCH | discovered | Update a workflow that Paula follows on its own |

## pay-type-templates

Ready-made pay type templates (Lohnarten-Vorlagen): preview and apply.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland pay-type-templates apply` | POST | discovered | Apply a pay type template |
| `pland pay-type-templates get-preview` | POST | discovered | Preview a pay type template |
| `pland pay-type-templates list` | GET | discovered | List pay type templates |

## pay-types

Pay types (Lohnarten) for salaries and absences.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland pay-types create-absence` | POST | legacy | Create absence pay type |
| `pland pay-types create-salary` | POST | legacy | Create salary pay type |
| `pland pay-types delete` | DELETE | legacy | Delete pay type |
| `pland pay-types get` | GET | legacy | Get pay type |
| `pland pay-types get-absences` | GET | legacy | List absence pay types |
| `pland pay-types get-salaries` | GET | legacy | List salary pay types |
| `pland pay-types update` | PATCH | legacy | Update pay type |

## payment-methods

Payment methods (Zahlungsarten).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland payment-methods create` | POST | legacy | Create payment method |
| `pland payment-methods delete` | DELETE | legacy | Delete payment method |
| `pland payment-methods list` | GET | legacy | List payment methods |
| `pland payment-methods update` | PATCH | legacy | Update payment method |

## payment-terms

Payment terms (Zahlungsbedingungen).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland payment-terms create` | POST | legacy | Create payment term |
| `pland payment-terms delete` | DELETE | legacy | Delete payment term |
| `pland payment-terms get` | GET | legacy | Get payment term |
| `pland payment-terms list` | GET | legacy | List payment terms |
| `pland payment-terms update` | PATCH | legacy | Update payment term |

## payments

Payments (Zahlungseingänge) booked against invoices.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland payments create-invoice` | POST | legacy | Create payment for invoice |
| `pland payments delete` | DELETE | legacy | Delete payment |
| `pland payments get` | GET | legacy | List payments |
| `pland payments get-by-id` | GET | legacy | Get payment details |
| `pland payments update` | PATCH | legacy | Update payment |

## pland-products

pland staff only: book or cancel pland products and demo invitations for a company.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland pland-products activate` | POST | discovered | Book pland products for a company (changes what it pays) |
| `pland pland-products create-demo-invitation` | POST | discovered | Invite a company to a pland product demo |
| `pland pland-products deactivate` | POST | discovered | Cancel pland products for a company (changes what it pays) |
| `pland pland-products get-demo-invitation` | GET | discovered | Show a company's pland demo invitation |
| `pland pland-products list` | GET | discovered | List a company's pland products and licences |
| `pland pland-products revoke-demo-invitation` | POST | discovered | Revoke a company's pland demo invitation |

## push-notifications

Push notifications of the current user: list, mark read, delete.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland push-notifications delete` | POST | legacy | Delete notifications |
| `pland push-notifications delete-all` | DELETE | legacy | Delete all notifications |
| `pland push-notifications delete-all-read` | DELETE | legacy | Delete all read notifications |
| `pland push-notifications list` | GET | legacy | List notifications |
| `pland push-notifications mark-all-as-read` | POST | legacy | Mark all notifications as read |
| `pland push-notifications mark-as-read` | POST | legacy | Mark notifications as read |
| `pland push-notifications mark-as-unread` | POST | legacy | Mark notifications as unread |

## qr

Render text as a QR code.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland qr get-code` | GET | discovered | Render text as a QR code |

## quality-control

Quality control (Qualitätskontrolle): assessments of objects, with images.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland quality-control create` | POST | documented | Create quality control entry |
| `pland quality-control delete` | DELETE | discovered | Delete a quality control |
| `pland quality-control get` | GET | documented | Get quality control entry |
| `pland quality-control list` | GET | documented | List quality control entries |

## rule-suggestions

Rules Paula suggested from earlier decisions: accept or dismiss.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland rule-suggestions accept` | POST | discovered | Accept a rule Paula suggested |
| `pland rule-suggestions dismiss` | POST | discovered | Dismiss a rule Paula suggested |
| `pland rule-suggestions list-pending` | GET | discovered | List the rules Paula suggested that wait for an answer |

## salary

Payroll rows (Lohn) per employee and job: hours, wages, release, lock, export.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland salary assign-time-tracking-to` | POST | discovered | Link a time tracking entry to its salary entry |
| `pland salary delete` | DELETE | legacy | Delete salary |
| `pland salary export-for-objects` | POST | legacy | Export salary data for objects |
| `pland salary export-rows` | POST | documented | Export salary rows |
| `pland salary export-rows-in-background` | POST | legacy | Export salary rows in background |
| `pland salary export-salaries-for-users` | POST | discovered | Export the salary list of all employees |
| `pland salary get` | GET | legacy | Get salary by ID |
| `pland salary get-chat` | POST | legacy | Get or create salary chat |
| `pland salary get-groups` | POST | legacy | Get salary groups |
| `pland salary get-overview-for-objects` | POST | legacy | Get salary overview for objects |
| `pland salary get-overview-for-users` | POST | legacy | Get salary overview for users |
| `pland salary get-user-absence-salaries` | GET | legacy | Get user absence salaries |
| `pland salary get-user-salaries` | GET | legacy | Get user salaries |
| `pland salary list-salaries` | GET | documented | List Salary |
| `pland salary lock-many-salaries` | POST | discovered | Lock several salary entries |
| `pland salary release-all-times-in-time-frame` | POST | legacy | Release all times in time frame |
| `pland salary release-job-occurrences` | POST | legacy | Release job occurrences |
| `pland salary release-using-job` | POST | legacy | Release salary using job |
| `pland salary release-using-time-tracking` | POST | legacy | Release salary using time tracking |
| `pland salary update` | PATCH | legacy | Update salary |

## search

Global search across all record types.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland search perform-global` | GET | legacy | Perform Global Search |

## service-products

Service products (Leistungen): products billed by time or effort, with a wage cost factor.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland service-products count` | GET | legacy | Count service products |
| `pland service-products create` | POST | legacy | Create a new service product |
| `pland service-products delete` | DELETE | legacy | Delete service product |
| `pland service-products get` | GET | legacy | Get service product by ID |
| `pland service-products get-distinct-values` | GET | legacy | Get distinct values for service products |
| `pland service-products get-last-number` | GET | legacy | Get last service product number |
| `pland service-products list` | GET | legacy | List all service products |
| `pland service-products update` | PATCH | legacy | Update service product |

## service-report

Service reports (Leistungsnachweise; API path serviceReports): create, sign, PDF, send, invoice.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland service-report add-documents-to` | POST | legacy | Add documents to service report |
| `pland service-report attach-documents-to` | POST | legacy | Attach documents to service report |
| `pland service-report attach-to-invoice` | POST | discovered | Add service reports to an existing invoice |
| `pland service-report create` | POST | legacy | Create service report |
| `pland service-report create-from-app` | POST | legacy | Create service report from app |
| `pland service-report create-invoices-from` | POST | discovered | Create invoices from service reports |
| `pland service-report delete` | DELETE | legacy | Delete service report |
| `pland service-report duplicate-many` | POST | discovered | Duplicate several service reports |
| `pland service-report generate-pdf` | POST | discovered | Generate one PDF that contains several service reports |
| `pland service-report generate-preview` | POST | discovered | Render a draft service report as a PDF preview |
| `pland service-report get` | GET | legacy | Get service report |
| `pland service-report get-count` | GET | legacy | Get service report count |
| `pland service-report get-distinct-values` | GET | discovered | Distinct values for a service report field |
| `pland service-report get-last-number` | GET | legacy | Get last service report number |
| `pland service-report get-pdf-url` | POST | discovered | Get a download URL for the PDF of a service report |
| `pland service-report get-template` | GET | discovered | Get a service report template |
| `pland service-report get-user` | GET | legacy | Get user service reports |
| `pland service-report list` | GET | legacy | List service reports |
| `pland service-report list-referenced-faktura-documents` | GET | legacy | List referenced faktura documents |
| `pland service-report list-templates` | GET | discovered | List service report templates |
| `pland service-report realize-positions` | POST | discovered | Turn service report positions into invoice positions |
| `pland service-report send` | POST | discovered | Send service reports by email |
| `pland service-report set-fixed` | POST | legacy | Set service reports to fixed |
| `pland service-report set-many-to-faktured` | POST | discovered | Mark several service reports as invoiced |
| `pland service-report set-to-faktured` | POST | legacy | Set service report to faktured |
| `pland service-report set-to-finished` | POST | legacy | Set service reports to finished |
| `pland service-report sign` | POST | legacy | Sign service report |
| `pland service-report update` | PATCH | legacy | Update service report |
| `pland service-report zip` | POST | discovered | Download several service reports as a ZIP archive |

## settings

Company settings: e-invoice upgrade, direct debit, leave policy and migration, access groups, time tracking.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland settings announce-company-einvoice-recheck` | GET | discovered | Announce an e-invoice recheck after editing the company |
| `pland settings announce-customer-einvoice-recheck` | GET | discovered | Announce an e-invoice recheck after editing a customer |
| `pland settings announce-einvoice-config-einvoice-recheck` | GET | discovered | Announce an e-invoice recheck after editing an e-invoice configuration |
| `pland settings announce-invoice-template-einvoice-recheck` | GET | discovered | Announce an e-invoice recheck after editing an invoice template |
| `pland settings announce-object-einvoice-recheck` | GET | discovered | Announce an e-invoice recheck after editing an object (customer site) |
| `pland settings announce-tax-rate-einvoice-recheck` | GET | discovered | Announce an e-invoice recheck after editing a tax rate |
| `pland settings apply-einvoice-upgrade-direct-debit-file` | POST | discovered | Apply an uploaded direct debit mandate file |
| `pland settings apply-einvoice-upgrade-extra-fields` | POST | discovered | Apply the extra fields setup of the e-invoice upgrade |
| `pland settings apply-einvoice-upgrade-import` | POST | discovered | Apply the import of the e-invoice upgrade |
| `pland settings apply-einvoice-upgrade-mandates` | POST | discovered | Apply mandate data to customers |
| `pland settings confirm-einvoice-upgrade-direct-debit` | POST | discovered | Confirm the direct debit step of the e-invoice upgrade |
| `pland settings confirm-einvoice-upgrade-direct-debit-templates` | POST | discovered | Confirm the invoice templates for direct debit |
| `pland settings confirm-einvoice-upgrade-own-marking` | POST | discovered | Confirm the customer marking step of the e-invoice upgrade |
| `pland settings convert-einvoice-upgrade-assignments` | POST | discovered | Convert assignments in the e-invoice upgrade |
| `pland settings convert-einvoice-upgrade-direct-debit-assignments` | POST | discovered | Convert direct debit assignments in the e-invoice upgrade |
| `pland settings create-access-group` | POST | discovered | Create an access group |
| `pland settings decide-einvoice-upgrade-customers` | POST | discovered | Set how invoices reach the given customers |
| `pland settings delete-einvoice-upgrade-extra-fields-config` | DELETE | discovered | Delete an e-invoice extra fields configuration |
| `pland settings fill-leave-missing-workdays` | POST | discovered | Fill in missing working days for the leave migration |
| `pland settings get-access-group` | GET | discovered | Get an access group |
| `pland settings get-einvoice-blocking` | GET | discovered | Check whether invoicing is blocked by the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-direct-debit` | GET | discovered | Get the direct debit step of the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-extra-fields` | GET | discovered | Get the extra fields step of the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-general` | GET | discovered | Get the general step of the e-invoice upgrade |
| `pland settings get-einvoice-upgrade-mandate-mapping` | GET | discovered | Get the mandate field mapping of the direct debit step |
| `pland settings get-einvoice-upgrade-status` | GET | discovered | Get the state of the e-invoice upgrade |
| `pland settings get-leave` | GET | discovered | Get the leave settings |
| `pland settings get-leave-absence-categories` | GET | discovered | List absence types with their leave category |
| `pland settings get-leave-migration` | GET | discovered | Get the state of the leave migration |
| `pland settings get-leave-missing-workdays` | GET | discovered | List contract versions without working days |
| `pland settings get-leave-policy-preset` | GET | discovered | Get a country preset of the leave policy |
| `pland settings get-leave-shadow-report` | GET | discovered | Get the shadow report of the leave migration |
| `pland settings get-time-tracking` | GET | discovered | Get the time tracking settings |
| `pland settings list-access-groups-with-default-groups` | GET | discovered | List access groups including the default groups |
| `pland settings list-einvoice-upgrade-assignment` | GET | discovered | List assignments with their own e-invoice settings |
| `pland settings list-einvoice-upgrade-assignments` | GET | discovered | List assignments to convert in the e-invoice upgrade |
| `pland settings list-einvoice-upgrade-customer-values` | GET | discovered | List e-invoice data of business and authority customers |
| `pland settings list-einvoice-upgrade-customers` | GET | discovered | List customers in the e-invoice upgrade |
| `pland settings list-einvoice-upgrade-direct-debit-customer-assignments` | GET | discovered | List assignments of direct debit customers |
| `pland settings list-einvoice-upgrade-direct-debit-customers` | GET | discovered | List direct debit customers in the e-invoice upgrade |
| `pland settings list-einvoice-upgrade-direct-debit-templates` | GET | discovered | List invoice templates for the direct debit step |
| `pland settings list-einvoice-upgrade-extra-fields-assignments` | GET | discovered | List assignments that use an e-invoice configuration |
| `pland settings list-einvoice-upgrade-extra-fields-targets` | GET | discovered | List targets for the extra e-invoice fields |
| `pland settings list-einvoice-upgrade-templates` | GET | discovered | List invoice templates in the e-invoice upgrade |
| `pland settings list-leave-policy-versions` | GET | discovered | List the versions of the leave policy |
| `pland settings preview-einvoice-upgrade-direct-debit-file` | POST | discovered | Preview an uploaded direct debit mandate file |
| `pland settings preview-einvoice-upgrade-import` | POST | discovered | Preview the import of the e-invoice upgrade |
| `pland settings probe-einvoice-upgrade` | POST | discovered | Check the e-invoice master data |
| `pland settings probe-einvoice-upgrade-customer` | POST | discovered | Recheck the e-invoice master data of a customer |
| `pland settings publish-leave-policy` | POST | discovered | Publish a new leave policy version |
| `pland settings read-einvoice-upgrade-direct-debit-file` | POST | discovered | Read a direct debit mandate file |
| `pland settings read-einvoice-upgrade-import` | POST | discovered | Read the import files of the e-invoice upgrade |
| `pland settings reopen-einvoice-upgrade-direct-debit` | POST | discovered | Reopen the direct debit step of the e-invoice upgrade |
| `pland settings reopen-einvoice-upgrade-own-marking` | POST | discovered | Reopen the customer marking step of the e-invoice upgrade |
| `pland settings request-leave-migration-from-admins` | POST | discovered | Ask the admins to run the leave migration |
| `pland settings resolve-einvoice-upgrade-extra-fields` | POST | discovered | Resolve the extra fields choice of the e-invoice upgrade |
| `pland settings save-einvoice-upgrade-assignment-value` | PATCH | discovered | Set an e-invoice field of an assignment |
| `pland settings save-einvoice-upgrade-customer-value` | PATCH | discovered | Set an e-invoice field of a customer |
| `pland settings save-einvoice-upgrade-general` | PATCH | discovered | Save the company data of the e-invoice upgrade |
| `pland settings save-einvoice-upgrade-recipient` | PUT | discovered | Set the e-invoice recipient of a customer |
| `pland settings save-leave-absence-categories` | POST | discovered | Save the leave category of absence types |
| `pland settings save-leave-negative-balance` | PUT | discovered | Set whether vacation balances may go negative |
| `pland settings save-salary` | POST | discovered | Save the salary settings |
| `pland settings set-absence-emails-activated` | POST | discovered | Turn the absence emails on or off |
| `pland settings set-absence-emails-text` | POST | discovered | Set the text of the absence emails |
| `pland settings set-absence-vacation` | POST | discovered | Save the vacation settings |
| `pland settings set-einvoice-upgrade-creditor-id` | POST | discovered | Set the SEPA creditor ID |
| `pland settings set-einvoice-upgrade-direct-debit-answer` | POST | discovered | Answer whether the company uses direct debit |
| `pland settings set-einvoice-upgrade-direct-debit-excluded` | POST | discovered | Exclude a customer from the direct debit step |
| `pland settings set-einvoice-upgrade-extra-fields-answer` | POST | discovered | Answer whether extra e-invoice fields are needed |
| `pland settings set-einvoice-upgrade-extra-fields-assignment-template` | POST | discovered | Set the invoice template of an assignment |
| `pland settings set-einvoice-upgrade-import-mandate-reference-source` | POST | discovered | Set where imported mandate references come from |
| `pland settings set-einvoice-upgrade-standard-terms` | PUT | discovered | Set the standard terms of the e-invoice |
| `pland settings start-einvoice-upgrade` | POST | discovered | Start the e-invoice upgrade |
| `pland settings start-leave-migration` | POST | discovered | Start the leave migration |
| `pland settings switch-einvoice-upgrade-private-only` | POST | discovered | Mark the company as invoicing private persons only |
| `pland settings switch-leave-engine` | POST | discovered | Switch the leave engine |
| `pland settings switch-to-einvoice-v2` | POST | discovered | Switch the company to e-invoicing v2 |
| `pland settings update-access-group` | PATCH | discovered | Update an access group |
| `pland settings update-einvoice-upgrade-extra-fields-config` | PATCH | discovered | Update an e-invoice extra fields configuration |
| `pland settings update-time-tracking` | POST | discovered | Update the time tracking settings |

## signals

Signals: things Paula noticed in the company's data that need attention.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland signals get-dashboard` | GET | discovered | Show the overview of Paula's signals |
| `pland signals list-items` | GET | discovered | List Paula's signals of one type |

## signing

Digital signatures (Unterschriften) on jobs and assignments.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland signing create` | POST | legacy | Create a new signing |
| `pland signing list-for-assignment` | GET | legacy | List signings for an assignment |
| `pland signing list-for-job` | GET | legacy | List signings for a job |

## sms

Callbacks for the SMS provider (status, clicked link); not for sending.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland sms callback` | POST | legacy | SMS status callback |
| `pland sms track-clicked-link` | POST | legacy | Track clicked SMS link |

## subscription

pland staff only: schedule a soft or full block of a company's account.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland subscription schedule-hard-ban` | POST | discovered | Schedule a full block of a company's pland account |
| `pland subscription schedule-soft-ban` | POST | discovered | Schedule a soft block of a company's pland account |

## suppliers

Suppliers (Lieferanten).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland suppliers create` | POST | legacy | Create supplier |
| `pland suppliers delete` | DELETE | legacy | Delete supplier |
| `pland suppliers get` | GET | legacy | Get supplier |
| `pland suppliers get-last-number` | GET | legacy | Get last supplier number |
| `pland suppliers list` | GET | legacy | List suppliers |
| `pland suppliers update` | PATCH | legacy | Update supplier |

## support

pland staff only: companies, Paula billing and token prices, registries, review tools.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland support apply-billing-change` | POST | discovered | Apply a change to how pland bills a company |
| `pland support delete-token-billing-model-price` | DELETE | discovered | Delete the token price of an AI model |
| `pland support generate-init-data` | POST | discovered | Create the standard data and settings for the company |
| `pland support generate-paula-company-description` | POST | discovered | Let AI write a company description for Paula |
| `pland support get-billing-audit` | GET | discovered | Show the change log of a company's pland billing |
| `pland support get-paula-billing` | GET | discovered | Show a company's Paula billing |
| `pland support get-paula-conversation-trace` | GET | discovered | Show the technical trace of a Paula chat |
| `pland support get-registry-current` | GET | discovered | Show the current version of a global registry |
| `pland support get-registry-history` | GET | discovered | Show the history of a global registry |
| `pland support get-token-billing` | GET | discovered | Show how Paula usage is turned into billed tokens |
| `pland support grant-paula-tokens` | POST | discovered | Credit free Paula tokens to a company |
| `pland support list-call-ratings` | GET | discovered | List AI ratings of Paula calls |
| `pland support list-companies` | GET | discovered | List all companies on pland |
| `pland support list-company-users` | GET | discovered | List the users of a company |
| `pland support list-paula-conversation-messages` | GET | discovered | List the messages of a Paula chat for review |
| `pland support list-paula-conversations` | GET | discovered | List Paula assistant chats for review |
| `pland support list-registries` | GET | discovered | List pland's global registries |
| `pland support normalize-paula-phones` | POST | discovered | Normalise a company's stored phone numbers for Paula |
| `pland support patch-token-billing-policy` | PATCH | discovered | Change how Paula usage is turned into billed tokens |
| `pland support preview-billing-change` | POST | discovered | Preview a change to how pland bills a company |
| `pland support provision-paula-manually` | POST | discovered | Set the phone number of a company's Paula by hand |
| `pland support put-token-billing-model-price` | PUT | discovered | Set the token price of an AI model |
| `pland support rerate-all-company-calls` | POST | discovered | Re-run the AI rating of Paula calls of all companies |
| `pland support retry-paula-deprovisioning` | POST | discovered | Retry removing a company's Paula phone setup |
| `pland support retry-paula-provisioning` | POST | discovered | Retry setting up a company's Paula phone assistant |
| `pland support seed-token-billing-model-prices` | POST | discovered | Fill in the default token prices of AI models |
| `pland support send-intercom-event` | POST | discovered | Send a user event to Intercom |
| `pland support set-company-is-demo` | PATCH | discovered | Mark a company as a demo company or not |
| `pland support set-company-user` | POST | discovered | Change which user pland support acts as in a company |
| `pland support update-company-settings` | PATCH | discovered | Change a company's support-only settings |
| `pland support update-intercom-user` | POST | discovered | Update a user's data in Intercom |

## surcharges

Surcharges (Zuschläge): extra pay rules by time, activity type or holiday.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland surcharges create` | POST | legacy | Create surcharge |
| `pland surcharges delete` | DELETE | legacy | Delete surcharge |
| `pland surcharges get` | GET | legacy | Get surcharge by ID |
| `pland surcharges list` | GET | legacy | List surcharges |
| `pland surcharges update` | PATCH | legacy | Update surcharge |
| `pland surcharges update-many` | PATCH | legacy | Batch update surcharges |
| `pland surcharges update-pay-type-relation` | POST | discovered | Add or remove pay types on several surcharges |

## task-automations

Paula automations: tasks Paula runs on its own, schedules, trial runs, limits.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland task-automations apply-setup` | POST | discovered | Set up several Paula automations at once |
| `pland task-automations create` | POST | discovered | Create an automation that Paula runs on its own |
| `pland task-automations delete` | DELETE | discovered | Delete a Paula automation |
| `pland task-automations get` | GET | discovered | Get a Paula automation |
| `pland task-automations get-limits` | GET | discovered | Show the limits of Paula's automations |
| `pland task-automations get-quota` | GET | discovered | Show how much of the automation quota is used |
| `pland task-automations get-setup` | GET | discovered | Show the Paula setup with suggested automations |
| `pland task-automations get-trial` | GET | discovered | Get the open trial run of a Paula automation |
| `pland task-automations list` | GET | discovered | List Paula's automations |
| `pland task-automations list-awaiting-setup` | GET | discovered | List automations that wait for their setup |
| `pland task-automations list-types` | GET | discovered | List the kinds of automation Paula offers |
| `pland task-automations list-upcoming-runs` | GET | discovered | List the automation runs coming up next |
| `pland task-automations preview-state-check` | POST | discovered | Preview the pre-check of a Paula automation |
| `pland task-automations run-now` | POST | discovered | Run a Paula automation now |
| `pland task-automations start-trial` | POST | discovered | Start a trial run of a Paula automation |
| `pland task-automations update` | PATCH | discovered | Update a Paula automation (on/off, autonomy) |

## task-runs

Runs of Paula automations: approve, answer, snooze, discard.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland task-runs answer-position` | POST | discovered | Answer Paula's question about one position of a run |
| `pland task-runs confirm-trial` | POST | discovered | Confirm a trial run and let the automation go live |
| `pland task-runs decide` | POST | discovered | Approve or reject what Paula proposes in a run |
| `pland task-runs delete` | DELETE | discovered | Delete a run of a Paula automation |
| `pland task-runs discard-trial` | POST | discovered | Discard a trial run of a Paula automation |
| `pland task-runs get` | GET | discovered | Get a run of a Paula automation |
| `pland task-runs get-open-count` | GET | discovered | Count Paula's open task runs |
| `pland task-runs list` | GET | discovered | List runs of Paula's automations |
| `pland task-runs set-revision-scope` | PUT | discovered | Choose which positions of a run Paula should redo |
| `pland task-runs snooze` | POST | discovered | Snooze a run of a Paula automation |

## task-types

Task types (Aufgabentypen).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland task-types create` | POST | documented | Create a new task type |
| `pland task-types delete` | DELETE | documented | Deletes a task type |
| `pland task-types get` | GET | documented | Get task type |
| `pland task-types list` | GET | documented | List task types |
| `pland task-types update` | PATCH | documented | Update task type |

## tasks

Tasks (Aufgaben): status, completion, kanban board, task templates.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland tasks complete` | POST | documented | Complete task |
| `pland tasks count-new` | GET | discovered | Count new tasks |
| `pland tasks create` | POST | documented | Create task |
| `pland tasks create-template` | POST | discovered | Create a task template |
| `pland tasks delete` | DELETE | discovered | Delete a task |
| `pland tasks delete-multiple` | POST | documented | Delete multiple tasks |
| `pland tasks delete-template` | DELETE | discovered | Delete a task template |
| `pland tasks generate-from-template` | POST | discovered | Generate tasks from a task template now |
| `pland tasks get` | GET | documented | Get task |
| `pland tasks get-forms` | GET | documented | Task forms |
| `pland tasks get-template` | GET | discovered | Get a task template |
| `pland tasks list` | GET | documented | List tasks |
| `pland tasks list-templates` | GET | discovered | List task templates |
| `pland tasks load-kanban-data` | POST | discovered | Load tasks for the kanban board |
| `pland tasks resolve` | POST | legacy | Resolve task |
| `pland tasks update` | PATCH | documented | Update task |
| `pland tasks update-status` | POST | discovered | Change the status of a task |
| `pland tasks update-template` | PATCH | discovered | Update a task template |

## tax-rates

Tax rates (Steuersätze) and the default rate.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland tax-rates create` | POST | legacy | Create tax rate |
| `pland tax-rates delete` | DELETE | legacy | Delete tax rate |
| `pland tax-rates get` | GET | legacy | Get tax rate by ID |
| `pland tax-rates get-default` | GET | legacy | Get default tax rate |
| `pland tax-rates list` | GET | legacy | List tax rates |
| `pland tax-rates update` | PATCH | legacy | Update tax rate |

## team-chats

Team chats: people and groups to add, Paula suggestions, voice transcription.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland team-chats get-suggestion-counts` | GET | discovered | Count open Paula suggestions per team chat |
| `pland team-chats list-people` | GET | discovered | List the people available for team chats |
| `pland team-chats list-people-groups` | GET | discovered | List employee groups for starting a team chat |
| `pland team-chats list-people-ids` | GET | discovered | List IDs of people available for team chats |
| `pland team-chats list-suggestions` | GET | discovered | List Paula suggestions for team chats |
| `pland team-chats set-suggestion-status` | PATCH | discovered | Close, ignore or reopen a Paula chat suggestion |
| `pland team-chats transcribe-message` | POST | discovered | Transcribe a voice message in the team chat |

## templates

Document templates (Vorlagen), and documents generated from them.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland templates count` | GET | discovered | Count document templates |
| `pland templates create` | POST | discovered | Create a document template |
| `pland templates download` | GET | discovered | Generate and download documents from a template |
| `pland templates get` | GET | discovered | Get a document template |
| `pland templates list` | GET | discovered | List document templates |
| `pland templates update` | PATCH | discovered | Update a document template |

## time-tracking

Time tracking (Zeiterfassung): start, stop, entries per user or job, approval state.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland time-tracking add-manually` | POST | legacy | Add time tracking manually (deprecated) |
| `pland time-tracking can-be-approved-by-target` | GET | legacy | Check if time tracking can be approved by target time |
| `pland time-tracking cancel` | POST | legacy | Cancel time tracking entry |
| `pland time-tracking count-new` | GET | discovered | Count new time trackings |
| `pland time-tracking filter` | GET | documented | Filter time tracking entries |
| `pland time-tracking get-active` | GET | legacy | Get active time tracking status |
| `pland time-tracking get-not-approved-stamps` | GET | legacy | Get not approved time tracking entries |
| `pland time-tracking get-timesheet` | GET | discovered | Get a time tracking entry |
| `pland time-tracking list-from-user` | GET | legacy | Get time tracking entries for a user |
| `pland time-tracking start-for-job` | POST | legacy | Start time tracking for a job |
| `pland time-tracking start-simple` | POST | legacy | Start simple time tracking |
| `pland time-tracking stop` | POST | legacy | Stop active time tracking |
| `pland time-tracking sync-offline` | POST | legacy | Sync single offline time tracking |
| `pland time-tracking un-cancel` | POST | legacy | Restore cancelled time tracking entry |

## upload

Uploads: images, CSV imports, camt bank statements.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland upload building-keys-csv` | POST | discovered | Import building keys from a CSV file |
| `pland upload camt-transactions` | POST | legacy | camt v8 xml upload |
| `pland upload csv` | POST | legacy | CSV import for various entities |
| `pland upload get-image-safe` | GET | legacy | Get image by upload ID |
| `pland upload image` | POST | legacy | Image upload |
| `pland upload list` | GET | legacy | List all uploads |

## upsell

Interest in pland products, for pland's sales; books nothing.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland upsell request-faktura-from-admins` | POST | discovered | Ask the admins to book pland's invoicing module |
| `pland upsell track-interest` | POST | discovered | Record interest in a pland product offer (tracking only) |

## users

Employees (Mitarbeiter): master data, contract and payroll data versions (Vertrags- und Lohndaten), vacation account (Urlaubskonto), tags.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland users count` | GET | legacy | Count users |
| `pland users create` | POST | documented | Create a new user |
| `pland users create-leave-correction` | POST | discovered | Book a correction on a vacation account |
| `pland users delete` | DELETE | documented | Delete user |
| `pland users delete-planned-contract-version` | DELETE | discovered | Delete a planned contract version |
| `pland users filter` | POST | legacy | Filter users with advanced criteria |
| `pland users generate-password` | POST | documented | Generate new password for user |
| `pland users get-all-employment-types` | GET | legacy | Get all employment types |
| `pland users get-available-tags` | GET | legacy | Get available user tags |
| `pland users get-by-id` | GET | documented | Get user by ID |
| `pland users get-by-number` | GET | documented | Get user by number |
| `pland users get-chat` | POST | legacy | Get or create user chat |
| `pland users get-distinct-values` | GET | legacy | Get user distinct values |
| `pland users get-last-number` | GET | documented | Get last user number |
| `pland users get-leave-account` | GET | discovered | Get the vacation account of an employee |
| `pland users get-leave-events` | GET | discovered | List the vacation account entries of an employee |
| `pland users get-leave-periods` | GET | discovered | List the leave periods of an employee |
| `pland users get-own` | GET | discovered | Get the user the API key belongs to |
| `pland users get-past-contract-versions` | GET | discovered | List contract versions of an employee |
| `pland users get-self-salaries` | GET | discovered | List your own salary entries |
| `pland users list` | GET | documented | List users |
| `pland users list-leave-notices-for` | GET | discovered | List the leave notices of an employee |
| `pland users move-planned-contract-version` | PATCH | discovered | Move a planned contract version to another date |
| `pland users preview-contract-version-leave` | POST | discovered | Preview the vacation effect of a contract change |
| `pland users publish-contract-version` | POST | discovered | Publish a new contract version |
| `pland users reverse-leave-event` | POST | discovered | Reverse a vacation account entry |
| `pland users send-smsto-all` | POST | legacy | Send SMS credentials to all users |
| `pland users set-device-token` | POST | legacy | Set device token for push notifications |
| `pland users set-home-location` | POST | legacy | Set user home location |
| `pland users set-last-time-active` | POST | legacy | Update user last active time |
| `pland users set-profile-image` | POST | legacy | Set user profile image |
| `pland users set-web-push-token` | POST | legacy | Set web push token for browser notifications |
| `pland users unassign-jobs-after-contract-end` | POST | discovered | Unassign an employee from jobs after their contract ends |
| `pland users update` | PATCH | documented | Update user |
| `pland users update-many` | PATCH | legacy | Update multiple users |
| `pland users update-own-language` | POST | discovered | Change your own language |
| `pland users update-tag-relation` | POST | discovered | Add or remove tags on several employees |

## webhooks

Webhooks: list, create, update, delete.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland webhooks create` | POST | documented | Create a new webhook |
| `pland webhooks delete` | DELETE | documented | Delete customer object |
| `pland webhooks list` | GET | documented | List Webhooks |
| `pland webhooks update` | PATCH | documented | Update Webhook |

## webinars

pland's webinars.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland webinars has-new` | GET | discovered | Check whether there is a new pland webinar |
| `pland webinars list` | GET | discovered | List pland's webinars |

## wrapper-templates

Tour templates (Tourvorlagen; called wrapper templates in the API).

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland wrapper-templates create` | POST | discovered | Create a tour template |
| `pland wrapper-templates delete` | DELETE | discovered | Delete a tour template |
| `pland wrapper-templates get` | GET | discovered | Get a tour template |
| `pland wrapper-templates list` | GET | discovered | List tour templates |
| `pland wrapper-templates update` | PATCH | discovered | Update a tour template |

## wrappers

Tours (Touren; called wrappers in the API): jobs one team does on one date.

| Command | Methode | Source | Beschreibung |
|---|---|---|---|
| `pland wrappers check-capacity` | POST | discovered | Check employee capacity for a tour |
| `pland wrappers create-from-template` | POST | discovered | Create a tour from a tour template |
| `pland wrappers delete` | DELETE | discovered | Delete a tour |
| `pland wrappers detach-job` | POST | discovered | Detach a job from a tour |
| `pland wrappers dissolve` | POST | discovered | Dissolve a tour |
| `pland wrappers duplicate` | POST | discovered | Duplicate a tour |
| `pland wrappers get` | GET | discovered | Get a tour |
| `pland wrappers list` | GET | discovered | List tours |
| `pland wrappers patch-v2` | PATCH | discovered | Update the schedule of a tour |
| `pland wrappers reassign` | POST | discovered | Reassign a tour to another employee |
| `pland wrappers reschedule` | POST | discovered | Reschedule tours |
| `pland wrappers update` | PATCH | discovered | Update a tour |
| `pland wrappers update-job-details` | POST | discovered | Update the jobs and route of a tour |
