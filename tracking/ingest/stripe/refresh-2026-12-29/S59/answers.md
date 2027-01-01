# S59 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S0061 · The Account object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-api-accounts-object.md` → `raw/stripe-api-accounts-object-2026-12-29.md`.

**What resource, event or operation does The Account object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 Accounts v1 reference documents the `account` object, including requested capability states and separate charge and payout enablement flags (lines 169–173, 188–192 and 230–231). A Connect platform retrieving a connected account receives the nullable `requirements` and `future_requirements` fields. Retrieving your own account with your own secret or restricted key omits both fields (lines 218–219 and 233–234).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `future_requirements` and `requirements` were described as nullable fields covering upcoming and current information needs and deadlines, without a retrieval-scope qualification (lines 218–219 and 233–234). On December 29, 2026, both descriptions retained that guidance and added that Connect platforms receive these fields when retrieving connected accounts, while callers retrieving their own account with their own secret or restricted key do not (lines 218–219 and 233–234). Handle omission separately from a resolved requirement. The captures do not establish when the documented behavior began.

Approved in the independent source review.

## S0090 · The Balance Transaction object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-balance-transactions.md` → `wiki/sources/source-stripe-api-balance-transactions-object.md` → `raw/stripe-api-balance-transactions-object-2026-12-29.md`.

**What resource, event or operation does The Balance Transaction object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference documents the returned Stripe `balance_transaction` object. Use `balance_type` to identify the affected balance and `net = amount - fee` to determine its signed change in the smallest currency unit. `status` indicates whether the net funds are `pending` or `available` in that balance. When conversion applies, interpret the nullable `exchange_rate` as a multiplier between the currencies’ smallest units (lines 34–56, 67–77 and 85–86).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the nullable `exchange_rate` description gave the multiplication rule and an EUR-to-USD example (lines 67–68). On 2026-12-29, it retains that rule and explicitly says to multiply the source amount in its smallest unit to obtain the destination amount in its smallest unit (lines 67–68). For JPY to USD, use the API multiplier directly on yen to get US cents. The example’s `0.64` equals `0.0064` USD per JPY. The captures establish a documentation clarification, not a change in API behavior.

Approved in the independent source review.

## S0189 · Create an order

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-climate.md` → `wiki/sources/source-stripe-api-climate-order-create.md` → `raw/stripe-api-climate-order-create-2026-12-29.md`.

**What resource, event or operation does Create an order document and what scope or prerequisite matters to a caller?**

`POST /v1/climate/orders` creates and returns a Climate order. Supply a Climate `product` ID and either an integer `amount` in the order currency’s smallest unit including fees or a decimal-string `metric_tons`. Stripe processes the order immediately and deducts payment from your Stripe balance (2026-12-29, lines 5–17, 52–56 and 67–72). The `2026-12-16.endive` example shows a test-mode `confirmed` order with no delivery timestamp, so it illustrates confirmation without delivery (lines 14 and 38–46).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe described `amount` as carbon removal units (lines 55–56). On 2026-12-29, it clarified that callers should supply a budget including fees in the order currency’s smallest unit, such as `1000` for 10.00 USD. Stripe orders the largest quantity that fits, and currency rounding can slightly alter the total (lines 55–56). Both dates require a Climate `product` ID and either `amount` or `metric_tons`. Use the latter for a requested tonnage (both captures, lines 52–56 and 67–68). The example changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument (both captures, lines 13–14). These edits establish no rollout date or change to the returned order example (both captures, lines 19–48).

Approved in the independent source review.

## S0323 · Types of events

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-api-events-types.md` → `raw/stripe-api-events-types-2026-12-29.md`.

**What resource, event or operation does Types of events document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference lists public snapshot events for `/v1` resources, their possible `data.object` types and their triggers. A subresource event does not trigger the corresponding parent event. Stripe creates **Selection required** events only if at least one webhook explicitly listens for the type. Selecting all events is insufficient (lines 7–16). This applies to `identity.verification_session.redacted`, the synchronous `issuing_authorization.request` and `reporting.report_type.updated`. For verification authorizations, access to `issuing_authorization.created` and `issuing_authorization.updated` is separately limited to private preview (lines 505–508, 620–633 and 965–968).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, the Terminal snapshot catalog listed only `terminal.reader.action_failed`, `terminal.reader.action_succeeded` and `terminal.reader.action_updated` (lines 1130–1143). December 29, 2026 retained those triggers (lines 1140–1153) and added `terminal.device_asset_version.app_review_approved` and `terminal.device_asset_version.app_review_rejected` with a `terminal.device_asset_version` object (lines 1130–1138), plus `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed` and `terminal.reader.deployment_succeeded` with a `terminal.reader` object (lines 1155–1168). Select the events for the stage you monitor. Review approval alone does not establish successful deployment to a reader. These documentation changes establish no rollout date or account eligibility.

Approved in the independent source review.

## S0371 · The Session object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-api-financial-connections-sessions-object.md` → `raw/stripe-api-financial-connections-sessions-object-2026-12-29.md`.

**What resource, event or operation does The Session object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference describes `financial_connections.session`. Read `accounts` for accounts collected for the holder and `permissions` for requested access, which does not establish a grant. The client uses the nullable `client_secret` to launch authentication. Only webview integrations use `return_url` after the user completes OAuth login in the native browser. The Customer with no collected accounts is a non-live example (lines 9–34, 41–54, 68–81, 95–96).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the Session example showed `filters.countries` as `["US"]`, and `livemode=false` was described for test mode (lines 25–30, 64–65). On 2026-12-29, it shows `filters.country` as `"US"`, and `false` explicitly covers every non-live object, including sandbox objects (lines 25–28, 62–63). Both references retain nullable `filters` and `true` for live objects (2026-11-07 lines 58–59, 64–65 and 2026-12-29 lines 56–57, 62–63). Treat `false` as non-live and verify the nested filter shape for your API version before changing parsing code. The example does not establish a rollout or a new request requirement.

Approved in the independent source review.

## S0586 · Create a plan

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-api-plans-create.md` → `raw/stripe-api-plans-create-2026-12-29.md`.

**What resource, event or operation does Create a plan document and what scope or prerequisite matters to a caller?**

A caller uses `POST /v1/plans` to create and receive a recurring billing Plan. Supply a supported lowercase three-letter ISO `currency` and a billing `interval` of `day`, `week`, `month` or `year`, with a maximum cadence of three years. Use one of `amount` or `amount_decimal` for per-unit pricing. Tiered pricing requires `tiers` and `tiers_mode` and cannot use `transform_usage`. The `2026-12-16.endive` example requires creating a Product first, while the parameter list marks `product` optional and accepts an existing ID or inline fields. Stripe identifies Prices as the backwards-compatible replacement (2026-12-29, lines 7–25, 55–79, 84–85, 96–109, 120–122).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, `product` described inline creation of a service Product and `metered` described aggregation from usage records (lines 96–97, 114–115). On 2026-12-29, `product` says Product and `metered` bills total usage reported for the period, with events sent to the Price’s attached meter as an example (lines 96–97, 114–115). Both captures allow an existing Product ID or inline fields, list `product` and `meter` as optional, default to `licensed` billing of the set quantity and return a Plan (lines 90–91, 96–97, 114–115, 120–122). Select `metered` for reported usage. The wording establishes neither a new Product eligibility rule nor a mandatory switch to meter events. The example version moved from `2026-10-28.endive` to `2026-12-16.endive` (line 21 in each capture), which does not establish a rollout date.

Approved in the independent source review.

## S0885 · The Reader object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-api-terminal-readers-object.md` → `raw/stripe-api-terminal-readers-object-2026-12-29.md`.

**What resource, event or operation does The Reader object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 Stripe REST reference describes `terminal.reader`. Callers can read the nullable most recent `action` and expand the nullable `device_deploy_group` and `location` identifiers using `expand` (lines 29–42, 139–140). The example shows a non-live simulated WisePOS E with `status=online` and `action=null` (lines 9–25). Network `status` is null for mobile readers, and Stripe advises against using it in flows that may block taking payments (lines 151–155).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the Reader reference listed only `last_seen_at` for the last backend report, in Unix milliseconds, and described `livemode=false` for test mode (lines 111–115). On 2026-12-29, it retains that field and unit, adds nullable `last_reported_at` in Unix seconds and explicitly describes `false` for all non-live objects, including sandbox objects (lines 130–137). Parse each timestamp in its own unit. Compared with 2026-11-07 lines 35–103 and 123–130, the 2026-12-29 reference also documents nullable `deployment_details`, expandable nullable `device_deploy_group`, nullable `software` and five more `device_type` values, `stripe_s700_devkit`, `stripe_s710_devkit`, `stripe_t600_devkit`, `verifone_ux700_devkit` and `verifone_v660p_devkit` (lines 35–45, 89–122, 145–155). Account for these values when decoding Reader objects. The captures establish no rollout date.

Approved in the independent source review.

## S1022 · Account event types

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts-event-types.md` → `raw/stripe-api-v2-core-accounts-event-types-2026-12-29.md`.

**What resource, event or operation does Account event types document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference lists public Accounts v2 thin events for Account lifecycle, platform or app connections, configurations, capability status, defaults, identity and requirements. An existing Account connecting to your platform or app triggers `v2.core.account.connected`, while an Account disconnecting triggers `v2.core.account.disconnected`. Because the payload is unversioned, the event processor must fetch the versioned event from the API or retrieve the resource’s current state (line 7 and lines 11–25).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 catalog listed Account creation, update and closure but no separate connection events (lines 11–23). The 2026-12-29 catalog adds `v2.core.account.connected` for an existing Account connecting to your platform or app and `v2.core.account.disconnected` for an Account disconnecting from it (lines 11–15). Handle these separately from creation and closure. Both captures require processing an unversioned thin payload by fetching the versioned event from the API or the resource’s current state (line 7 in each). The comparison establishes no rollout date.

Approved in the independent source review.

## S1024 · The Account object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts-object.md` → `raw/stripe-api-v2-core-accounts-object-2026-12-29.md`.

**What resource, event or operation does The Account object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference describes `v2.core.account`, which stores an entity’s identity and product configurations. Configurations can be assigned at creation or added later and determine the available Stripe-hosted Dashboard access options. Read `rejection` for Account-level rejection information. It is null if the platform has not rejected the Account (Attributes, lines 108–130, 141–151 and 171–172). The Customer and Merchant example omits `rejection` (lines 9–104).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `metadata` was followed by `requirements` with no `rejection` attribute listed (lines 168–172). On December 29, 2026, the Account reference added nullable `rejection` between those fields (lines 168–175). Handle null when the platform has not rejected the Account. The configuration-dependent `dashboard` choices remain `express`, `full` and `none` on both dates (lines 141–151 in each). The revised wording and links establish no new access rule or rollout date.

Approved in the independent source review.

## S1026 · Update an account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts-update.md` → `raw/stripe-api-v2-core-accounts-update-2026-12-29.md`.

**What resource, event or operation does Update an account document and what scope or prerequisite matters to a caller?**

Use `POST /v2/core/accounts/{id}` with a v2 Account ID to update that Account and receive an Account object. Platforms in mandated countries such as France must supply an `account_token` despite its optional listing. The example updates profile and identity details and requests both in the response. The request does not specify configurations, and the response alone does not establish when Customer and Merchant were applied (2026-12-29, lines 12–38, 47–50). A deactivated configuration cannot be updated, and identity fields cannot be set on a Customer-only Account (2026-12-29, lines 89–93, 122–151, 172, 198, 254, 258–259).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Dashboard choices already depended on enabled configurations, and `unsupported_field_for_configs` mentioned responsibilities only (lines 101–111, 157–196, 248). On 2026-12-29, the error names both `dashboard` and `defaults.responsibilities`. Check the current configurations before setting either. Five additional HTTP 400 entries distinguish an Account that cannot be updated regardless of fields, an unsupported configuration update, a capability the platform cannot request for connected accounts, restricted or rejected capability provisioning authority, and unrequested or pending configuration provisioning authority (lines 101–111, 159, 173, 186, 194, 200, 253). Check the applicable authority or configuration before retrying. Changing fields cannot resolve `account_update_not_supported`. The example version moved from `2026-10-28.endive` to `2026-12-16.endive` and the response country changed from `us` to `US` (both dates, lines 14, 64). Neither example establishes a rollout date or a new input casing requirement.

Approved in the independent source review.

## S1069 · Create an Inbound Transfer

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-api-v2-money-management-inbound-transfers-create.md` → `raw/stripe-api-v2-money-management-inbound-transfers-create-2026-12-29.md`.

**What resource, event or operation does Create an Inbound Transfer document and what scope or prerequisite matters to a caller?**

Call `POST /v2/money_management/inbound_transfers` to pull bank funds into a Financial Account. Supply `amount` and currency, a verified bank credential in `from`, and the receiving Financial Account and currency in `to`. Per-transfer and rolling weekly limits vary by account and rail. Where the scheme requires a mandate, an active `InboundTransferMandate` must authorize Stripe to debit the PaymentMethod. Managed-account creation returns HTTP 400. The operation returns an `InboundTransfer` object. The `2026-12-16.endive` example shows a US bank account, USD and a successful debit history with conflicting test IDs and `livemode=true`, so it establishes no live outcome or timing guarantee (December 29, 2026 L7–29, L35–87, L91–110, L119–124).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For v2 Inbound Transfer creation, November 7, 2026 documented optional freeform `description` (L91–107). December 29, 2026 adds optional `metadata` for structured key-value pairs while retaining `description` and the same required `amount`, `from` and `to` objects (L91–110). Use `metadata` when structured information is useful. Both captures require an active `InboundTransferMandate` when the scheme requires one. December omits November’s UK Bacs example without documenting an exemption (November L116, December L119). The sample changes from `2026-10-28.endive` to `2026-12-16.endive` and substitutes placeholders for concrete IDs. Keep `from.payment_method` and `to.financial_account` unchanged as field names (both L14–22). The return type and illustrated debit history are unchanged (November L61–87, L105–107, December L61–87, L108–110). These edits establish no rollout date.

Approved in the independent source review.

## S1072 · The Inbound Transfer object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-api-v2-money-management-inbound-transfers-object.md` → `raw/stripe-api-v2-money-management-inbound-transfers-object-2026-12-29.md`.

**What resource, event or operation does The Inbound Transfer object document and what scope or prerequisite matters to a caller?**

For `v2.money_management.inbound_transfer`, callers determine current status from the most recent `transfer_history` entry’s `type`. `amount` is what will land in the destination Financial Account balance. The US bank debit progressing from queued through processing to succeeded is an example, not a required sequence (December 29, 2026, lines 19–62, 71–75, 92–96).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, the v2 Inbound Transfer object documented freeform `description` but no separate `metadata` attribute (lines 80–90). On December 29, 2026, it retains `description` and adds `metadata` as a nullable map (lines 80–93). Callers reading structured key-value pairs should handle a null map. Continue using the latest history entry’s `type` for status (November 7, lines 92–93 and December 29, lines 95–96). The object reference establishes no change to request requirements or rollout date.

Approved in the independent source review.

## S1076 · Create an Outbound Payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-api-v2-money-management-outbound-payments-create.md` → `raw/stripe-api-v2-money-management-outbound-payments-create-2026-12-29.md`.

**What resource, event or operation does Create an Outbound Payment document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference documents `POST /v2/money_management/outbound_payments`. Supply `amount` with currency, `from` for the source Financial Account and balance type, and `to` for the payout destination. The recipient account must be configured as a recipient and have the capabilities and features required for this payment. Supply `recipient_verification` where recipient-name verification is mandated. If `hitl_confirmation_required` is returned, the requester must confirm in the Dashboard before execution. Creation returns an Outbound Payment object. The `2026-12-16.endive` USD example shows `livemode=false` and `status=processing`, which does not establish arrival (lines 11–29, 62–72, 78–85, 96–104, 110, 172–176, 187).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

November 7, 2026 documented recipient amount and count limits and approval errors (lines 142–143, 170–172, 178–185). December 29, 2026 retains them and adds HTTP 400 `outbound_payment_amount_limit_exceeded` for an Outbound Payment and `transaction_limit_exceeded` for an Outbound Payment or Outbound Transfer that would exceed a sending limit on your account. Handle these separately from recipient limits. On HTTP 403 `hitl_confirmation_required`, the requester must confirm the operation in the Dashboard before it can execute (lines 143, 171–173, 180, 184–187). The example changes from `2026-10-28.endive` to `2026-12-16.endive` and replaces two test IDs with placeholders. Both captures retain the same required objects, non-live processing response and descriptor restrictions of 3–22 characters for most payout methods, 500 for FinancialAccount payout methods and no profanity (both dates, lines 14–27, 33–85, 99–100). These documentation changes do not date a rollout.

Approved in the independent source review.

## S1084 · The Received Credit object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-api-v2-money-management-received-credits-object.md` → `raw/stripe-api-v2-money-management-received-credits-object-2026-12-29.md`.

**What resource, event or operation does The Received Credit object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference documents `v2.money_management.received_credit` for the receiving Financial Account. Use `type` to select the originating Stripe balance transfer or external bank transfer details. The example shows a succeeded ACH credit only (lines 9–49, 65–69, 77–78 and 104–111). While `pending`, processing continues. If Stripe rejects the credit, the balance stays unchanged. A return to the originator bank deducts the original amount. Success updates the balance, but funds may remain unavailable with delayed availability (lines 83–102).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The November 7, 2026 ACH example used `bank_transfer.origin_type=us_bank_account` and `bank_transfer.us_bank_account.network` (lines 19–29). The December 29, 2026 example uses `bank_transfer.originating_bank_account.type=aba`, shows account details and a null `account_holder_name` under `aba`, and places `network=ach` directly under `bank_transfer` (lines 23–36). It also adds `amount_received` and `livemode=true` to the example (November lines 9–41, December lines 9–49). Both fields were already defined, and the attribute descriptions are unchanged (November lines 43–103, December lines 51–111). Check ACH parsing and test fixtures against the illustrated paths. These example changes establish neither a new request requirement nor a rollout date.

Approved in the independent source review.

## S0002 · Acceptable verification documents by country

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-account-setup.md` → `wiki/sources/source-stripe-acceptable-verification-documents.md` → `raw/stripe-acceptable-verification-documents-2026-12-29.md`.

**For Acceptable verification documents by country, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

If you receive a Stripe verification request, check Settings → Business → Account status for what the account still needs, select the country and document type, and upload separate evidence for each requirement through the Dashboard. Do not email documents. Account status identifies outstanding requests, and uploading does not guarantee approval. If rejected, check the reason, correct the document and re-upload it, or contact Stripe Support for help (December 29, 2026 lines 13–38, 1086–1122). Where a country lacks listed or acceptable address evidence, the guide accepts a utility bill or bank statement issued within the last 6 months and lists exceptions for US people added to non-US accounts, China-based owners and directors, Singapore-based accounts and Turkey-based representatives (lines 148–162). Despite the Dashboard-only instruction, line 17 separately directs API submitters to include `verification.document.back` when the reverse contains required information. The guide does not establish who can use that route.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For API submissions where the reverse contains required information, the November 7, 2026 guide named `document_back` and the December 29, 2026 guide names `verification.document.back` (line 17 in each). Both retain the Dashboard-only upload instruction, email prohibition and correction process (November lines 867–903, December lines 1086–1122). November required a passport when residence and account countries differed and repeated that rule under India, whose general list limited passports to non-Indian citizens (lines 24, 440–446). December omits those instructions and India’s detailed identity, address and bank evidence lists (lines 13–24, 751–769 versus November lines 440–472, 517–525). That omission does not establish a policy reversal. December newly documents US operations proof, including a 5-year age limit, account matching and one PDF for multiple documents of the same type, and expands country-specific ownership and director information (December lines 98–117, 179–452 versus November lines 104–138). Bills of lading illustrate the PDF rule. India’s entity and turnover lists moved without changing the document counts for sole proprietorships and individuals (November lines 476–503, December lines 44–73).

Approved in the independent source review.

## S0003 · Set up two-party approvals

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-security.md` → `wiki/sources/source-stripe-account-approvals.md` → `raw/stripe-account-approvals-2026-12-29.md`.

**For Set up two-party approvals, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

By default, only Administrators can create or edit Stripe approval rules, with one active rule per action. Supported actions include approval rule creation, update or deletion and subscription creation or cancellation through Subscription API `create` or `cancel`. Currency conversion, outbound payment, outbound transfer and payout creation require an agent-tagged key for approval coverage. Single-user accounts can save two-party rules only with that actor condition (December 29, 2026 lines 13–33, 35–51, 116–118). `Block` rejects immediately. `Require approval` pauses the action for a different designated reviewer using the web Dashboard or Dashboard mobile app version 2.96.0 or later. Denial makes no changes and unapproved requests expire after 14 days. Approval triggers automatic execution. Under `v2.core.approval_request`, `approved` records the decision and `succeeded` or `failed` reports execution (lines 43–46, 53–61, 102–114).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe listed subscription creation and cancellation without naming methods and included cancellation in agent-tagged key defaults (lines 17–23, 65–73). On December 29, 2026, it specifies Subscription API `create` or `cancel` for approval coverage and `cancel` for the existing cancellation default. It also lists creating, updating or deleting an approval rule as eligible for review (lines 17–24, 66–74). Both guides prohibit self-approval and retain the 14-day expiry for unapproved requests (November lines 58–60, December lines 59–61). The justification example still updates `reason` on the approval request, but its `Stripe-Version` changes from `2026-10-28.preview` to `2026-12-16.preview` (November lines 81–90, December lines 82–91). The example establishes no required upgrade.

Approved in the independent source review.

## S0007 · Activity logs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-security.md` → `wiki/sources/source-stripe-activity-logs.md` → `raw/stripe-activity-logs-2026-12-29.md`.

**For Activity logs, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

To audit account security activity, use a secret API key with **Activity logs → Read** and send `Stripe-Version: 2026-11-18.preview` on every request. Logs identify the actor, timestamp, affected resources and context. For organization activity, use an organization API key with Read permission and `2026-11-18.preview` or a later version supporting `logs_from`. Omission returns only direct organization logs. Specify both `@self` and `@organization_members` for organization-wide activity, or `@organization_members` for member accounts alone. An empty array is invalid. Targeting one account with `Stripe-Context` returns only that account’s logs and precludes `@organization_members`. One identity action can yield multiple records with distinct IDs and account contexts. List visibility takes at least 10 minutes, and polling adds delay. Retrieval by ID returns `not_found` for missing records, records outside the six-month retention window or records belonging to another account (December 29, 2026, lines 20, 28, 233–261, 269–279).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 specified `2026-09-30.preview` and ascending `created` order (lines 20, 150–152). December 29, 2026 specifies `2026-11-18.preview` for requests and omits the ordering statement. It newly explains that organization callers need an organization API key with **Activity logs → Read** and `2026-11-18.preview` or a later version supporting `logs_from`. Include both `@self` and `@organization_members` to cover the organization and its accounts. The default excludes member accounts. The three-account password example illustrates possible multiple records per action (December lines 20, 235–261). Compared with November’s action list (lines 28–142), December documents user access since October 15 with `2026-10-28.preview` or later, email verification, password reset requests, two-step authentication method additions, removals and resets, payout, App, Connect, data export and event destination actions since November 23, and Radar actions since December 11 (December lines 60–68, 93–151, 172–229). Both list updates to existing two-step authentication methods (November line 114, December line 125). Both retain Read permission, six-month retention, at least 10 minutes before list visibility and up to 10 days of polling with the stored URL and unchanged filters before restarting pagination (November lines 20, 144, 152–158, December lines 20, 28, 261–267).

Approved in the independent source review.

## S0013 · Link Agent Wallet

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-agents-link-agent-wallet.md` → `raw/stripe-agentic-commerce-agents-link-agent-wallet-2026-12-29.md`.

**For Link Agent Wallet, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, an agent can spend money the customer adds to Link without further approval up to and including the customer’s threshold. For a specific spend request, the customer approves the purchase and Link returns a one-time credential the agent can use to pay. Issuance does not confirm payment. Requested scopes also govern access to transactions, balances and details from accounts the customer shares (lines 15–19). The guide lists agent payments for US and Canadian customers and financial insights for US customers, regardless of where the integrating business or sellers are based (lines 36–39). The Link API requires customer-specific OAuth. Only financial insights require a Stripe account registered for Financial Connections. A company hosting the agent is responsible for financial data in its application (lines 43–53).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, an integration could request either or both of two capabilities. On December 29, 2026, the guide adds payments from a customer-funded Link balance without approval at or below the customer’s threshold and describes any combination allowed by the requested scopes. The midnight ticket purchase illustrates that option and establishes no timing requirement or launch date. Both captures retain customer approval and a one-time credential for specific spend requests and limit financial insights to accounts the customer shares (November 7, lines 15–18 and December 29, lines 15–19). Both list US and Canadian customers for agent payments and US customers for financial insights (November 7, lines 35–38 and December 29, lines 36–39).

Approved in the independent source review.

## S0025 · Monetize your Model Context Protocol (MCP) server

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-machine-payments.md` → `wiki/sources/source-stripe-agentic-commerce-monetize-mcp.md` → `raw/stripe-agentic-commerce-monetize-mcp-2026-12-29.md`.

**For Monetize your Model Context Protocol (MCP) server, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe’s December 29, 2026 experimental integration covers one-time purchases by agents that support MCP and can handle MPP over HTTP (lines 7–11). The seller needs SPT access, a valid Stripe profile and a fulfillment flow. For Connect routing, the seller needs the connected account ID and must select the platform or connected account profile according to charge type (lines 63–74). The MCP tool validates the request and returns a link. In the SPT-only Node example, the agent retries a `402` challenge with an SPT, and the separate HTTP endpoint verifies payment before completing the order and returning confirmation with an MPP receipt. The guide also mentions stablecoins (lines 11, 23–30, 41–50 and 246–255). Replace the browser placeholder with your own checkout and add production authentication and controls. Nonprofits or platforms must still provide any required donation acknowledgment or tax receipt (lines 15, 30 and 308–320).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe called `STRIPE_PROFILE_ID` your Stripe profile identifier and told Connect users routing funds to have the connected account ID ready (lines 67–74). On December 29, 2026, Stripe retained those prerequisites and clarified that the agent uses the profile ID as the network ID when issuing an SPT. Connect charge type determines whether to use the platform’s or connected account’s profile. The guide links to the selection rules without spelling out the mapping (lines 67–74). Both dates already used `STRIPE_PROFILE_ID` as `networkId` in the one-time SPT example and showed direct charges on the connected account and destination charges on the platform (both captures, lines 148–150, 181, 246–255 and 322–344). The change clarifies setup without changing the example code.

Approved in the independent source review.

## S0031 · Accept service bookings and payments from agents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-sellers-use-cases-booking.md` → `raw/stripe-agentic-commerce-sellers-use-cases-booking-2026-12-29.md`.

**For Accept service bookings and payments from agents, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide describes how a service business can support browsing agents through existing website checkout or expose booking operations through APIs or MCP tools. Stripe Checkout UIs include WebMCP calls, and enabling Link lets customers authorize through Link Agent Wallet without additional integration work. Direct integrations can use their own schema, subject to agent-specific requirements (lines 11–34). In the typical Link Agent Wallet flow, the customer authorizes payment, the agent passes the credential to the seller, and the seller processes payment and confirms the booking. Payment can accompany booking creation (lines 38–47). Before direct checkout completes, the seller returns supported handlers, final amount, currency and expiry. Agents can set expiry up to 365 days after issuance for non-recurring credentials or 5 years for recurring credentials, subject to country restrictions (lines 192–198). The seller processes the credential and returns the booking state and payment result. For an SPT scoped to the seller’s Stripe profile, the PaymentIntent example uses `payment_method_data[shared_payment_granted_token]` with `confirm=true` and `2026-09-30.preview`. For another processor, Stripe directs the seller to contact its Stripe representative to discuss SPT resolution availability and access requirements (lines 258–276). If the seller doesn’t accept SPTs, the agent sends a tokenized card. The example `confirmed` and `succeeded` states illustrate a successful outcome without guaranteeing it (lines 300–323).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 listed a Stripe account and profile plus a booking API or MCP server as prerequisites. December 29, 2026 also describes website navigation and existing checkout, while retaining flexible direct interfaces and possible partner requirements (November lines 9–28 and December lines 11–34). Both direct sellers to return handlers, final amount, currency and expiry before checkout completes. November gave a single maximum of 180 days after issuance. December names the agent as setting up to 365 days for non-recurring credentials or 5 years for recurring credentials after issuance, subject to country restrictions, and explicitly describes Link Agent Wallet support for one-time, multi-use, recurring, subscription and merchant-initiated payments (November lines 162–168 and December lines 192–198). The Stripe handler example changes the Link instrument’s `network_id` to `business_profile` and the handler environment from `production` to `livemode`. These are example edits. The SPT PaymentIntent field `payment_method_data[shared_payment_granted_token]`, `confirm=true` and example version `2026-09-30.preview` remain unchanged (November lines 193–202, 234–243 and December lines 223–232, 264–273). November advised replaying the original response for the same key and payload, returning HTTP 409 for a changed payload and retaining records for at least 24 hours. December retains example `Idempotency-Key` headers but omits that advice. The omission establishes no runtime change (November lines 250, 297, 326–330 and December lines 280, 327, 360–364).

Approved in the independent source review.

## S1139 · Build a prebuilt subscription page with Stripe Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-checkout-subscriptions-quickstart.md` → `raw/stripe-billing-quickstart-2026-12-29.md`.

**For Build a prebuilt subscription page with Stripe Checkout, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 hosted Checkout sample, the developer sets a lookup key on a recurring Price, resolves the Price ID on the server, creates a Session in `subscription` mode with a publicly accessible success URL and redirects the customer to the returned Session URL (lines 23–29, 227–245, 578–610). Before portal testing, configure the portal in the same sandbox as the API keys and recurring Price (lines 251–259). After successful payment and redirect, the application verifies `active` before granting paid access. For feature fulfillment, listen for active entitlement summary updates at the event destination and list the customer's active entitlements. The Node.js handler only logs updates and leaves fulfillment calls commented out (lines 33–37, 261–267, 663–703).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the portal example retrieved `customer_id`. On 2026-12-29 it retrieves `customer_account` and explicitly directs developers to configure the portal in the same sandbox as the API keys and recurring Price before testing. Both dates allow either customer model and recommend storing the identity with the authenticated user in production (November lines 17, 63, 235–241 and December lines 17, 63, 251–259). November's React instructions described the server opening the browser. December specifies Node.js 22.12 or later and keeping the server and React client running, with a separate terminal for the standalone client (November lines 261–265, 1588–1600 and December lines 279–289, 411–423). The Java sample now returns HTTP 400 for a missing signature header when an endpoint secret is configured, where November checked signatures only when both were present (November lines 1473–1485 and December lines 1441–1459). This example edit leaves the guide's signing-secret setup and post-payment `active` check unchanged (November lines 243–249 and December lines 261–267).

Approved in the independent source review.

## S1153 · Apply custom balances to subscription invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-customer-balance.md` → `raw/stripe-billing-scripts-customer-balance-2026-12-29.md`.

**For Apply custom balances to subscription invoices, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 public preview guide, you author and verify `computeAppliedCustomerBalance` for subscription invoices only. Use `billing.customer_balance_application` without the prorations signup form and test in a sandbox before production (lines 43–55, 67, 183–206 and 293–300). On every call return `appliedCustomerBalance` in the invoice currency and its smallest unit. Positive debits cannot exceed the available debit balance, negative credits require a positive invoice and cannot exceed its total in magnitude, and zero applies nothing. Stripe adjusts the balance automatically (lines 234–237, 271–275 and 302–309). Script errors trigger standard behavior for that operation. With the script active, both line-item update APIs return `4xx` for invoices with tiered pricing (lines 19–21 and 68).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, authors were told to follow the prorations walkthrough for app creation and upload (line 47). On December 29, 2026, the guide retained that workflow but specified `billing.customer_balance_application` and explicitly said to skip the prorations signup form because customer balance application was documented in public preview without an access request (line 47). The new Dashboard label explanation describes an existing `@displayName` example, not a new validation requirement (November lines 85–88, December lines 74 and 87–90). Both captures restrict the script to subscription invoices, retain the tiered-item update errors and impose the same currency and signed amount limits (November lines 67–68 and 300–307, December lines 67–68 and 302–309).

Approved in the independent source review.

## S1154 · Customize discount calculations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-discount-calculation.md` → `raw/stripe-billing-scripts-discount-calculation-2026-12-29.md`.

**For Customize discount calculations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide lets you create a custom coupon without requesting preview access. Choose an available Stripe-authored calculator or complete upload review and install your own app in the coupon’s account or sandbox. Configure your extension during coupon creation instead of activating it on the Billing customizations page. Stripe must approve your own script before live installation and use. Verify the discount on a sandbox subscription invoice before live use (lines 9, 36–38, 265–270, 293). Stripe validates one non-negative discount up to the gross amount in the same currency and falls back to zero without retry on failure (lines 167, 238–244). In portal cancellation flows, customers see the coupon name and duration without predicted savings. Stripe calculates the discount after application. Active prebilling excludes retention offers, and portal subscription-update confirmations cannot use custom coupons (lines 295–307).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 invited early-access requests, referred authors to the prorations walkthrough and excluded Customer Portal retention coupons (lines 9–19, 46, 66). December 29, 2026 says no preview request is needed and specifies `commerce.discount_calculation`, upload review, installation in the coupon’s environment, Stripe approval before live installation and use, and configuration during coupon creation instead of activation on the Billing customizations page (lines 9, 36–38). December adds a sandbox subscription invoice check before live use and documents cancellation retention offers except with active prebilling. It excludes portal subscription-update confirmations (lines 293–307). Both captures state that when a quote with an extension-backed custom coupon is accepted, Stripe recalculates the discount for the resulting invoice or subscription (November lines 70–74 and December lines 61–65). The capped-percentage example, sandbox testing and zero fallback without retry remain unchanged (November lines 79–139, 253, 266 and December lines 69–130, 244, 257).

Approved in the independent source review.

## S1156 · Customize subscription prorations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-prorations.md` → `raw/stripe-billing-scripts-prorations-2026-12-29.md`.

**For Customize subscription prorations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide lets you select a Stripe-authored script or write a TypeScript script that runs on Stripe’s managed runtime. Use `billing.prorations` as the extension point ID. The custom `prorateItems` method is private preview only and planned for deprecation (lines 9–27). You configure the script account-wide for proration-event items, excluding one-off invoice items without complete service periods. `proration_behavior` controls creation timing (lines 39–42). Return every input key with a displayed period retaining the original end date. Divide that period’s duration by the full price interval in seconds for positive debits or by the corresponding debit’s service duration for negative credits. The maximum factor is 1,000. Extremely high absolute factors cause customers to be over-credited or over-debited (lines 54–59, 130–131, 347–352, 363). The example reverses the signs, and the guide conflicts on whether Stripe ignores a wrong-sign factor or raises a validation error. If the script errors, Stripe uses standard functionality for the affected operation. Verify amounts in a sandbox before production (lines 29–31, 139–140, 174–175, 246–255, 339–359).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 invited early-access requests and already described Stripe-authored and custom TypeScript scripts. December 29, 2026 replaces that invitation with guidance naming the `billing.prorations` extension point and explaining Dashboard label comments. It explicitly identifies `prorateItems` as private preview only and planned for deprecation (November lines 9–21, 58–69, 172–185 and December lines 9–27, 63–77). Both captures retain account-wide scope, eligibility limited to proration-event items, exclusion of one-off invoice items without complete service periods, `proration_behavior` timing control, the same signed duration ratios and the 1,000 maximum (November lines 89–92, 383–392 and December lines 39–42, 343–352). The whole-day rounding example moved unchanged. Best-practice references now use camelCase matching the existing types, with no new calculation requirement (November lines 94–159, 211–218, 336–340, 400–406 and December lines 100–107, 225–229, 265–330, 367–373).

Approved in the independent source review.

## S1263 · Analyze and query meter usage

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-analytics.md` → `raw/stripe-billing-subscriptions-usage-based-analytics-2026-12-29.md`.

**For Analyze and query meter usage, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Developers can request public-preview access and use `GET /v1/billing/analytics/meter_usage` to retrieve aggregated usage for a customer and time interval, optionally grouping or filtering dimensions, filtering by tenant or querying multiple meters. Upgrading to `2025-09-30.preview` requires new field names and pagination handling. The example shows only a non-live response with `rows.has_more` false. Usage can lag, so check `refreshed_at` and account for 15-minute timestamp truncation. Exceeding the separate limit of 100 requests per second per account returns HTTP `429`. The guide establishes neither individual access nor final invoice totals (December 29, 2026, lines 9–31, 33–95, 116–133, 244–256).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe linked the `2025-09-30.preview` changes but illustrated top-level `data`, read `bucket_start_time` and `bucket_value` in chart code, and recommended `data_refreshed_at` (lines 29, 114–123, 161–172, 242). On December 29, 2026, Stripe explicitly tells developers upgrading from earlier versions to adopt the renamed fields and paginated response. The example and freshness advice now agree on `rows.data`, `starts_at`, `value` and `refreshed_at` (lines 29–31, 116–133, 175–186, 256). Both guides describe request-access public preview and already query with `starts_at`, `ends_at` and `meters[].meter` (November lines 11–15, 35–43, December lines 11–15, 37–45). December corrects the tenant description to match the existing `user_id` filter (November lines 62–75, December lines 64–77). November’s error example says `start_time` should not exceed `end_time` (lines 268–270). December’s example shows an invalid `ends_at` of 1735689600 earlier than `starts_at` of 1738368000 and says `ends_at` must be later (lines 282–284). These example edits alone do not establish new API rules.

Approved in the independent source review.

## S2600 · Accept carbon removal payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-climate.md` → `wiki/sources/source-stripe-climate-orders-quickstart.md` → `raw/stripe-climate-orders-quickstart-2026-12-29.md`.

**For Accept carbon removal payments, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Your server creates a Climate Order after the customer pays an invoice or completes Checkout payment, or after your linked bank top-up succeeds. The bank account must permit Stripe debits and have sufficient funds. The December 29, 2026 Checkout example processes `checkout.session.completed` and `checkout.session.async_payment_succeeded` only when `session.payment_status === 'paid'` and `session.metadata.climate_product` is present. The invoice and top-up examples check Climate Product metadata on `invoice.paid` and `topup.succeeded` respectively (lines 219–245, 453–486). In production, create orders offline and handle duplicates. Creation reserves carbon removal, debits your Stripe balance and starts delivery tracking. The Dashboard confirms creation, not delivery (lines 223–227, 303–305).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Checkout example checked only Climate Product metadata on `checkout.session.completed` (lines 448–458). On December 29, 2026, it also handles `checkout.session.async_payment_succeeded` and checks both `session.payment_status === 'paid'` and Climate Product metadata before creating an order on either event (lines 464–475). This changes the example. Both captures already directed the integration to wait for Checkout payment completion, create orders offline in production and handle duplicates (November lines 219–223, December lines 235–239). December adds Dashboard key lookup directions to SDK setup, while both captures already instructed Next.js users to configure keys and a webhook secret (November lines 13–157, 259–261, December lines 13–173, 275–277).

Approved in the independent source review.

## S2617 · Use the Accounts v2 API in your existing integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-connect-accounts-v2-migrate-integration.md` → `raw/stripe-connect-accounts-v2-migrate-integration-2026-12-29.md`.

**For Use the Accounts v2 API in your existing integration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

An existing Connect platform can keep v1 or adopt Accounts v2 in stages. Stripe recommends setting up v2 event delivery first, then switching Create, Update and Retrieve calls. Existing v1 Accounts need no modification for v2 access, but a new one might take up to 10 minutes. `v2.core.account.created` signals readiness for v2 requests. A v1 Customer cannot be referenced directly in Accounts v2. Migrate its data to a new customer-configured Account or add `customer` to an existing connected account and pass its ID in `customer_account`. The illustrated Stripe balance subscription flow requires active merchant `card_payments` and removes the need for a separate Customer. It does not demonstrate successful payment (December 29, 2026, lines 9–33, 58–128).

To receive both formats, the platform verifies v1 snapshots with `constructEvent()` and v2 thin notifications with `parseEventNotification()` at separate destinations, each with its own `whsec_` secret. For updates to a v2 Account representing the connected account itself, select **Your account** for v2 and **Connected accounts** for v1. For Accounts representing its customers, both formats use **Connected accounts** for direct charges and **Your account** for indirect charges created on the platform (lines 134–191). Disabling v1 support only blocks v1 Account creation. To close a v2 Account with `customer` or Global Payouts capabilities, the platform must use `POST /v2/core/accounts/{id}/close` because v1 deletion returns `v2_account_deletion_only` (lines 130–132).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both November 7 and December 29, 2026 recommend staged migration, retain the possible 10-minute wait for `v2.core.account.created` and require active merchant `card_payments` for the illustrated balance flow. The Account examples change from `2026-10-28.preview` to `2026-12-16.preview` and replace the sample Account ID with a variable. These edits establish no new version requirement (both captures, lines 19–23, 38–89, 97–113).

November 7 described dual event formats and scopes but broadly illustrated any Account property change as triggering `v1.account.updated` (lines 130–172, 183–187). December 29 retains the scopes, narrows that example to merchant properties triggering v1 `account.updated`, and explicitly requires separate snapshot and thin destinations to receive both formats. Use each destination’s own secret with `constructEvent()` for v1 or `parseEventNotification()` for v2. Reusing the secret or method rejects the other destination’s events (lines 134–145, 161–182, 193–197).

Where November 7 ended interoperability guidance with Customer migration, December 29 adds the v1 creation-only policy and the mandatory v2 closure route for Accounts with `customer` or Global Payouts capabilities (November lines 115–130, December lines 115–134). The v1-only cases remain, including connected-account OAuth and recipient service agreements. December adds that new integrations might need to enable v1 support. November’s general Global Payouts direction becomes Connect cross-border payouts for connected accounts abroad where supported and Global Payouts for other recipients or unsupported countries (November lines 189–204, December lines 199–216).

Approved in the independent source review.

## S2630 · Integrate with Connect embedded components

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-embedded-payments-quickstart.md` → `raw/stripe-connect-connect-embedded-components-quickstart-2026-12-29.md`.

**For Integrate with Connect embedded components, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 web quickstart, the platform developer passes the connected account ID and selected components to `v1/account_sessions` on the server, returns the resulting `client_secret` and initializes Connect.js in the browser with a publishable key and `fetchClientSecret` (lines 1139–1161, 1191–1199). After successful initialization, `StripeConnectInstance` handles Stripe requests and UI updates for the mounted components. The Payments example requests refund management, dispute management and capture, which does not establish eligibility or successful execution of those actions (lines 25–48, 417–419, 1195–1199). Stripe recommends restricting the server key to Account Sessions and warns against sending personally identifiable information with the illustrated test key (lines 21–23, 50–52).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For the Connect web quickstart, the listed AccountSession SDK minimums rose from Python `>=12.4.0` and Java `>=29.4.0` on 2026-11-07 to Python `>=12.5.0` and Java `>=29.5.0` on 2026-12-29. The installation instructions changed with them (November lines 9–17, 886–915 and December lines 9–17, 892–921). Node stayed at `>=18.4.0` while sample manifests changed from `17.6.0` to `18.4.0`, matching the existing install command (November lines 14, 451, 465, 644, 661, 846 and December lines 14, 457, 471, 650, 667, 852). The Java sample replaced maps with typed builders for the same Payments features. Both captures still direct the platform to create an `AccountSession` for the connected account on the server and initialize Connect.js with a publishable key and client-secret callback (November lines 140–155, 1133–1151, 1185–1193 and December lines 140–161, 1139–1157, 1191–1199).

Approved in the independent source review.

## S2639 · Using Custom connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-custom-accounts.md` → `raw/stripe-connect-custom-accounts-2026-12-29.md`.

**For Using Custom connected accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For platforms already using legacy connected account types, the 2026-12-29 guide directs the platform to use API version `2014-12-17` or later, reference Stripe’s services agreement in its terms and check supported-country eligibility. UAE, India and Thailand platforms cannot self-serve and must contact Stripe to begin onboarding. UAE platforms can use only UAE Custom accounts with destination charges without `on_behalf_of` or separate charges and transfers. Platforms outside Mexico need further review to make Mexican Custom accounts settlement merchants (lines 11–17, 30–43). French platforms must use account tokens. Platforms building their own onboarding must review and update requirements at least every six months (lines 26–28). Set `type=custom`, request the appropriate capabilities and use the country of primary operation, which defaults to the platform’s country if omitted. The US example specifically requests `card_payments` and `transfers` (lines 49–65). Success returns account information including the ID for `Stripe-Account` requests. Country and capabilities alone allow receipt of only a small amount of funds. The platform must supply further identity information for payouts and good standing, and unanswered information requests may cause Stripe to disable payouts (lines 36, 72–89).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the legacy Custom guide described creation and limited receipt of funds in terms of country alone (lines 49, 89). On 2026-12-29, it explicitly includes `type` and requested capabilities in the creation guidance, documents that omitted `country` defaults to the platform’s country and describes limited receipt with country and capabilities (lines 49, 89). Both dates retained the regional eligibility restrictions, instructed platforms to supply `type=custom`, country and appropriate capabilities, showed the same US request and required more identity information for payouts and good standing (lines 37–41, 57–65, 89). The December wording clarifies the instructions without establishing a new API requirement. Both dates list the US, Canada, UK, EEA and Switzerland for cross-border payments-balance flows, require the same region otherwise and describe errors for unsupported borders or balances. November called these flows cross-border transfers and linked to Connect cross-border payouts. December calls them cross-border payouts and points to Global Payouts for other regions (both dates, line 68). The revised webhook definition leaves the platform’s instruction to monitor and respond as needed to `account.updated` through its Connect webhook unchanged (both dates, line 99).

Approved in the independent source review.

## S2643 · Customize the Express Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-express-dashboard.md` → `wiki/sources/source-stripe-connect-customize-express-dashboard.md` → `raw/stripe-connect-customize-express-dashboard-2026-12-29.md`.

**For Customize the Express Dashboard, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform sets Express Dashboard branding and previews feature changes in a sandbox with a test connected account before going live. Enabling **Collect eventually due requirements** lets connected accounts see and submit missing `eventually_due` requirements in the Express Dashboard, including when the platform requests information through remediation links (December 29, 2026, lines 11–32). When Stripe bears connected-account negative balances, the platform cannot disable payment viewing, refunds, dispute management or refunds and disputes balance top-ups. Pricing and eligibility can also affect visibility (lines 34–47). For destination charges, follow the PaymentIntent’s `latest_charge` to its Transfer. For separate charges and transfers, start with the Transfer. In both cases, the platform calls Update Charge with the Transfer’s `destination_payment` ID and sets `Stripe-Account` to the connected account’s ID. The description becomes visible on that account’s Charge once written (lines 49–95). The platform can customize Stripe emails and toggle first-payout SMS notifications for Express Dashboard accounts in certain countries, which the guide does not name (lines 99–109).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the destination-charge instructions said to find the latest charge but linked to `#payment_intent_object-charges`. On December 29, 2026, they named `latest_charge` and linked directly to `#payment_intent_object-latest_charge` (line 61 in each capture). Both curl examples changed the account ID placeholder from `CONNECTEDACCOUNT_ID` to `CONNECTED_ACCOUNT_ID` (lines 71 and 91 in each capture). Both dates direct platforms to follow the latest Charge to its Transfer for destination charges or start with the Transfer for separate charges and transfers, then use its `destination_payment` ID with Update Charge and set `Stripe-Account` to the connected account’s ID (lines 61–66 and 83–86 in each capture). The edits clarify the field and examples without adding a requirement. Branding, feature restrictions and communication settings were unchanged (lines 11–47 and 99–109 in both captures).

Approved in the independent source review.

## S2646 · Change the owner of a connected account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-dashboard-change-connected-account-owner.md` → `raw/stripe-connect-dashboard-change-connected-account-owner-2026-12-29.md`.

**For Change the owner of a connected account, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide gives only the current owner authority to transfer a full Dashboard account. Contact Stripe support if that owner is unreachable or lacks Dashboard access. An Express owner can transfer ownership. If the owner is unreachable or has lost Dashboard access, a platform administrator can step in only when the platform bears loss liability. Contact Stripe support if Stripe bears it. The administrator manages ownership without a Stripe-hosted Dashboard (lines 17–19). For administrator transfers, the platform must verify business information and both owners’ identities and emails, confirm the change with the connected account and document the new owner’s affiliation and authority. The new email cannot be tied to a Stripe account created with SSO (lines 23–27). The administrator accepts the terms, submits the transfer and completes 2FA. The platform bears transfer risk (lines 31–38). Ownership changes immediately if the new email identifies a Stripe account with existing access. Otherwise Stripe invites the new owner to accept and, if needed, create an account. The transfer remains pending until acceptance and the invitation can be canceled while pending (lines 42–52).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide called the status **Pending transfer** but directed readers to **Transfer pending** for cancellation (lines 34, 42). On December 29, 2026, both passages use **Transfer pending** (lines 43, 52). Both captures reserve full Dashboard transfers for the current owner and direct readers to Stripe support if that owner is unreachable or lacks access. Express owners can transfer ownership. If an Express owner is unreachable or lacks access, the administrator can step in only when the platform bears loss liability. Stripe liability directs readers to support. The example changed from Stripe-Managed Risk to Managed Risk without changing that test. Administrators still manage ownership without a Stripe-hosted Dashboard, and verification and SSO email restrictions remain unchanged (November 7 lines 11–23, December 29 lines 17–27). Both retain platform transfer risk, 2FA, immediate ownership for a Stripe account with existing access and a cancelable invitation awaiting acceptance otherwise (November 7 lines 25–42, December 29 lines 33–52).

Approved in the independent source review.

## S2649 · Manage individual accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-dashboard-managing-individual-accounts.md` → `raw/stripe-connect-dashboard-managing-individual-accounts-2026-12-29.md`.

**For Manage individual accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A platform user opens the connected account’s details. If Actions required appears, the platform or connected account must act to prevent or remove capability restrictions. Depending on the requirement and account configuration, the platform can submit information, send the holder an account-specific remediation link or contact Stripe. Some issues require Stripe Support. An absent list means no capability action is required (December 29, 2026, lines 23–25, 52–78). To pull funds from the connected account’s Stripe balance into the platform balance, the user needs at least Administrator privileges and the platform must be liable for negative balances. Account Debits require legally binding consent, cost extra and cover Australia, Canada, the EEA, Hong Kong, Japan, New Zealand, Switzerland, the UK and the US, subject to a same-region pairing or a supported cross-border corridor (lines 111–117). Removing a full-Dashboard account ends platform payment and API access and permanently loses controlled settings even after reconnection. The Stripe account continues independently (lines 121–125).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide gave 540 days without activity for holding some verifications. On December 29, 2026, it gives 180 or 240 days in Europe depending on Stripe-hosted Dashboard access, without assigning each period to an access state, and retains 540 days elsewhere (November line 30, December line 27). November limited Account Debits to same-region accounts. December also permits supported cross-border corridors, lists Australia and replaces Europe with the EEA, Switzerland and the UK. Japan remains a same-region example. Platform liability for negative balances, at least Administrator privileges, legally binding consent and additional cost remain unchanged (November lines 117–123, December lines 111–117). Both captures say the platform sees the full Dashboard even for Express and Custom accounts and the connected account cannot see emails sent through the support form. December replaces `stripe-account-header` with `Stripe-Account` in the description and specifies that the email creates a new case in the platform’s Support Center (November lines 34, 48, December lines 31, 45).

Approved in the independent source review.

## S2650 · View onboarding insights

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-onboarding.md` → `wiki/sources/source-stripe-connect-dashboard-onboarding-insights.md` → `raw/stripe-connect-dashboard-onboarding-insights-2026-12-29.md`.

**For View onboarding insights, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A Connect platform uses the compliance page to monitor conversion and identify drop-off by funnel stage and requirements collection page. Only connected accounts using hosted or embedded onboarding with platform controls enabled count, even on mixed integrations. API-only accounts are excluded (December 29, 2026, lines 9–13, 52–56). From the first hosted account link click or embedded component render, the rates measure explicit submission within 24 hours, activation of all initially requested capabilities except local payment methods within 7 days, and a first successful card payment or first payout within 14 days. Steps can be skipped and a payment or payout can precede full enablement (lines 19–36, 40–50). Data refreshes daily and typically trails by two days (line 122).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide defined requirements collection as one funnel stage and went from advice on non-sequential steps directly to filters (lines 33, 38–54). On December 29, 2026, it also documented drop-off by individual onboarding page and listed the step names, including a private-preview W-8/W-9 summary when the platform requests form completion and a separate tax identification summary when Stripe must collect the information (lines 52–56, 105–106). These are conditional page descriptions, not new universal collection requirements. Both captures limit metrics to hosted or embedded onboarding with platform controls enabled and retain the same 24-hour submission, 7-day enablement and 14-day first payment or payout windows from onboarding start (November 7 and December 29, lines 13–21, 31–36).

Approved in the independent source review.

## S2665 · Supported appearance options

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-embedded-appearance-options.md` → `raw/stripe-connect-embedded-appearance-options-2026-12-29.md`.

**For Supported appearance options, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Developers styling Stripe Connect embedded components on a website must use the supported `appearance` properties. Optional `appearance.variables` apply to all such components in the application. `fontSizeBase` scales other font sizes and accepts `1px`–`40px`, `0.1em`–`4em` or `0.1rem`–`4rem`. `spacingUnit` and `borderRadius` accept pixels only. CSS overrides are unavailable, and choosing `dialog` (default) or `drawer` cannot eliminate required popups such as user authentication. Mobile SDKs have separate references (2026-12-29, lines 11–22, 24–35 and 130–136).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For web Connect embedded components, the 2026-11-07 guide limited `fontSizeBase` to pixels. The 2026-12-29 guide specifies `1px`–`40px` and also accepts `0.1em`–`4em` or `0.1rem`–`4rem`. Both retain the `16px` example and pixel-only `spacingUnit` and `borderRadius` rules (2026-11-07 and 2026-12-29, lines 33–35). Only the `buttonPaddingX` example changed from `4px` to `8px`. Both guides require pixels for that property and neither identifies the example as a default (2026-11-07 and 2026-12-29, lines 43–44 and 54).

Approved in the independent source review.

## S2675 · Express Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-express-dashboard.md` → `wiki/sources/source-stripe-connect-express-dashboard.md` → `raw/stripe-connect-express-dashboard-2026-12-29.md`.

**For Express Dashboard, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide recommends that the platform generate a single-use, account-specific link to the Express Dashboard login page. Use Account Links v2 with `account_dashboard` for Accounts v2 or Login Links v1 for Accounts v1. Connected accounts authenticate by SMS or email. Sandbox accounts require the platform link, while live accounts can also sign in directly with their account email and a code. Use a supported browser because embedded web views are unsupported (lines 76–97). For currency management, the platform must enable multi-currency settlement before connected accounts can choose supported settlement currencies. **Convert** applies to available funds between eligible enabled currencies. The guide directs platforms to requirements and an access request (line 35).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe recommended single-use, account-specific login links and required login links in sandboxes without distinguishing API models (lines 88–100). On December 29, 2026, Stripe specifies Account Links v2 with `account_dashboard` for Accounts v2 and Login Links v1 for Accounts v1, including sandbox access. Single-use account-specific links, SMS or email authentication and live-only direct sign-in remain unchanged (lines 76–91). Both captures cover settlement and conversion in Balances. November 7 labels them private preview and shows an email registration example (lines 35–47). December 29 replaces that passage with **Manage currencies** for supported settlement currencies, explicit platform enablement of multi-currency settlement for settlement currency management, and **Convert** for available funds between eligible enabled currencies. It still points to access requests. Removing the example and preview label does not establish general availability (line 35).

Approved in the independent source review.

## S2687 · Identity verification for connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-onboarding.md` → `wiki/sources/source-stripe-connect-identity-verification.md` → `raw/stripe-connect-identity-verification-2026-12-29.md`.

**For Identity verification for connected accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For connected accounts where the platform is responsible for collection and submission, the platform provides user information to Stripe, which attempts verification and may request ID or proof of address. Requirements vary by country, requested capabilities, business type and structure, service agreement and risk. The US company fields are examples. Stripe temporarily pauses charges or payouts if information is missing or unverified at applicable thresholds, usually based on elapsed time or charge volume. Even after verification, platforms must monitor for and prevent fraud and must not rely on Stripe’s verification to satisfy independent legal KYC or verification requirements (2026-12-29 lines 9–24, 28–43).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Stripe described platform collection, presented up-front and incremental collection in one unversioned section and referenced `business_type` and `company[structure]` (lines 14, 43–56, 83, 96). On 2026-12-29, Stripe explicitly scopes the guide to platforms responsible for collecting and submitting requirements, presents both choices separately for Accounts v2 and v1, identifies the earlier fields as v1 and adds v2 `identity.entity_type` and `identity.business_details.structure` (lines 9, 45–58, 83–94, 121, 134). Both dates retain `eventually_due` up front, `currently_due` incrementally and `collection_options.future_requirements=include` for future collection. The version-specific links and revised signup wording establish no new collection requirement (2026-11-07 lines 45, 56 and 2026-12-29 lines 49, 58, 85, 94).

Approved in the independent source review.

## S2693 · Build your Connect integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-interactive-platform-guide.md` → `raw/stripe-connect-interactive-platform-guide-2026-12-29.md`.

**For Build your Connect integration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform chooses a business model and one or more monetization options. In the platform model sellers collect payments directly and pay Stripe fees. In the marketplace model the platform collects payments and distributes funds. The guide recommends a funds flow and responsibilities and offers a tailored quickstart and prompt (2026-12-29 lines 7–11, 21–34). Its Managed Risk loss protection requires direct charges. Destination charges and separate transfers require the same region unless eligible for Connect cross-border payouts. Destination charges also allow the platform to designate the connected account as settlement merchant with `on_behalf_of`. Disallowed transfers error, and the platform must have enough available funds for separate transfers (lines 44–50, 65–79). Under platform liability the platform reviews accounts, monitors risk and handles remediation. Under Stripe-managed risk Stripe monitors, intervenes and seeks recovery. The guide describes both Dashboard options for that setup without confirming Express API version or live eligibility (lines 89–112, 140–158).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 both destination charges and separate transfers listed only Connect cross-border payout eligibility as an exception to the same-region rule (lines 65, 75). On 2026-12-29 destination charges add setting the connected account as settlement merchant with `on_behalf_of`. Separate transfers retain the earlier exception, and disallowed transfers still error for both flows (lines 67, 79). Both dates require direct charges for the described Managed Risk protection and describe full and Express Dashboard support under Stripe-managed risk (November lines 50, 108, December lines 50, 112). November marked Express with Stripe negative-balance responsibility as public preview and instructed platforms to replace the generated generally available version with `2026-10-28.preview` in the SDK when creating accounts (lines 154–158). December omits that instruction without establishing general availability or a replacement version (lines 140–158). The fitness platform’s 1% fee remains illustrative, and recurring seller subscriptions remain optional despite revised wording (November lines 19–21, 32–36, December lines 15–19, 30–34).

Approved in the independent source review.

## S2707 · Accept a payment using destination charges

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-payments.md` → `wiki/sources/source-stripe-connect-marketplace-tasks-accept-payment-destination-charges.md` → `raw/stripe-connect-marketplace-tasks-accept-payment-destination-charges-2026-12-29.md`.

**For Accept a payment using destination charges, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The marketplace platform creates a Stripe-hosted Checkout Session server-side in `payment` mode and redirects the customer to the returned URL. It specifies the connected account as the transfer destination, supplies up to 100 line items and a success URL, and may take an application fee. In the illustrated fee flow, the full amount transfers after capture to the connected account’s pending balance before the fee returns to the platform (2026-12-29, lines 19–45). The platform is the default merchant of record and bears Stripe fees, refunds and chargebacks. Subject to stated exceptions, cross-region payments require PaymentIntent `on_behalf_of` to designate the connected account as settlement merchant. Using it requires both `recipient` and `merchant` configurations, although the example omits it (lines 9–17, 27–38). The event table treats `checkout.session.completed` as authorization despite broader prose. Some methods take 2–14 days to confirm. Use server-side webhooks and fulfill delayed payments on `checkout.session.async_payment_succeeded` or email the customer to request a new order on `checkout.session.async_payment_failed` (lines 63–77).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For marketplace destination charges through Stripe-hosted Checkout, the 2026-11-07 table called `payment_intent_data[application_fee_amount]` `Required for Connect` and described an embedded form (lines 19, 43–45). The 2026-12-29 table marks the fee optional and says items appear on the Stripe-hosted checkout page (lines 19, 43–45). Both captures require a transfer destination, line items capped at 100 and a success URL, and describe the same post-capture fee flow (both dates, lines 42–45). The `payment` mode example changes only the destination placeholder from `{{CONNECTEDACCOUNT_ID}}` to `{{CONNECTED_ACCOUNT_ID}}`. The field and sample fee of `123` remain unchanged (both dates, lines 34–37).

Approved in the independent source review.

## S2713 · Onboard your connected account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-onboarding.md` → `wiki/sources/source-stripe-connect-marketplace-tasks-onboard.md` → `raw/stripe-connect-marketplace-tasks-onboard-2026-12-29.md`.

**For Onboard your connected account, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The marketplace platform must offer onboarding after creating and prefilling the connected account. The holder confirms prefilled information before accepting the Connect agreement. Hosted onboarding requires a browser outside embedded web views and a single-use link delivered only to the authenticated holder in the app. Both redirect URLs require HTTPS in live mode, while sandboxes permit HTTP. Embedded onboarding uses the `recipient` account and an Account Session with `account_onboarding` enabled. The guide shows v1 and private-preview v2 requiring access (2026-12-29 lines 9–24, 98–100, 142, 196, 261–298). A hosted return can mean **Save for later** and carries no state. Check requirements directly or through `v2.core.account[requirements].updated`. If Recipient `stripe_balance.stripe_transfers.status` is not `active` and `status_details.code` is `requirements_past_due`, offer a new Account Link. Handle other codes separately. The embedded exit callback records exit only (2026-12-29 lines 146–153, 169, 304–308).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the marketplace guide required HTTPS for both hosted redirect URLs in sandboxes and live mode and said HTTP failed at creation (line 139). On 2026-12-29 it allows sandbox HTTP but still requires live HTTPS (line 142). For both onboarding paths, the earlier guide identified upcoming requirements by `requested_reasons.code` equal to `future_requirements` (2026-11-07 lines 107, 320). The later guide requests the Account’s `future_requirements` property with `include=future_requirements` (2026-12-29 lines 110, 345). Up-front collection still covers current and eventual requirements, while incremental collection covers only currently due requirements. The hosted request changed from `2026-10-28.preview` to `2026-12-16.preview` and now shows the `eventually_due` setting already described in November (2026-11-07 lines 68–86, 2026-12-29 lines 68–87). Embedded onboarding still enables `account_onboarding` in a v1 Account Session. December also documents a private-preview v2 example using `2026-12-16.preview` and directs readers to request access (2026-11-07 lines 260–271, 2026-12-29 lines 261–294). Neither capture treats a hosted return as proof of completion (2026-11-07 lines 143–150, 2026-12-29 lines 146–153).

Approved in the independent source review.

## S2717 · Migrate your onboarding and requirement update flows to Stripe-hosted or embedded onboarding

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-onboarding.md` → `wiki/sources/source-stripe-connect-migrate-from-api-onboarding.md` → `raw/stripe-connect-migrate-from-api-onboarding-2026-12-29.md`.

**For Migrate your onboarding and requirement update flows to Stripe-hosted or embedded onboarding, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Connect platforms using API onboarding can migrate initial collection and requirement updates in full or in part. Hosted Account Links let account users supply outstanding requirements or edit all accessible information, without locking prefilled fields. For selective collection, use embedded Account onboarding initially and Account onboarding or Account management with `only` or `exclude` as appropriate. Account management cannot handle risk verifications. The notification banner can handle them after initial onboarding, renders only for outstanding requirements and permits eventual and future collection choices but no individual filters. Hosted forms and embedded components reflect current requirements when accessed or rendered. Platforms must update retained API flows when requirements change or they expand onboarding to a new country (2026-12-29 lines 9–15, 21–35, 54–58, 73, 79–87, 99–108).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Copy platform branding was an alternative for branding the hosted form. On 2026-12-29, platforms are told to upload the icon and logo even if previously added, and the switch is described as applying to new connected accounts (both captures lines 25–26). November grouped collection and policy options under Account Session creation. December keeps external account collection there and places the other options at component mount time, correcting the exclusion list from components to requirements (2026-11-07 lines 66–70, 94–100 and 2026-12-29 lines 66–69, 93–98). Both captures prohibit individual banner filters, but December explicitly permits eventual and future collection choices (2026-11-07 lines 56, 101 and 2026-12-29 lines 56, 99). Deferring external account collection until after the first transaction remains an example, and platforms still maintain API-managed requirements (2026-11-07 lines 84–88 and 2026-12-29 lines 83–87).

Approved in the independent source review.

## S2727 · Connect OAuth reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-oauth.md` → `wiki/sources/source-stripe-connect-oauth-reference.md` → `raw/stripe-connect-oauth-reference-2026-12-29.md`.

**For Connect OAuth reference, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 reference requires a platform to send the user to Stripe with `client_id`, `response_type=code` and explicit `scope=read_write`. Omission or `read_only` produces an error. Only registered extensions can use `read_only`. The June 2021 restriction on connecting accounts controlled by another platform applies to `read_write` platforms and exempts extensions (lines 13–15, 38–51). On success, the platform exchanges the code once within five minutes using a matching live or test key. The response identifies the connected account by `stripe_user_id`. Reuse revokes the connection (lines 88–94, 116–141, 168–170). Both token and deauthorization requests accept a secret key or a restricted key with Connect OAuth Write permission, even though the examples show secret keys (lines 124–135, 205–213). To rotate a compromised token, use the saved original refresh token and match the exposed token’s mode and scope. Stripe immediately revokes the previous matching token. Without the saved refresh token, the guide directs the platform to revoke access (lines 149–162). Deauthorization requires a connected Standard account and matching connection mode. Return of the submitted `stripe_user_id` confirms revocation. The platform loses Dashboard and API access while the account holder retains access. Dashboard removal permanently resets platform controls (lines 195–227, 245–249).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe listed the `read_only` default and extension-only explicit use but left platform omission unresolved. On December 29, 2026, Stripe retained the default and explicitly says platforms must send `read_write` or receive an error, including when they omit `scope`. It directs developers needing read-only access to Stripe Apps (both captures, line 51). November described secret keys for exchange and deauthorization (lines 124, 191). December also permits restricted keys with Connect OAuth Write permission and specifies `invalid_client` without it (lines 124–135, 205). December adds instructions to rotate an exposed token using the saved refresh token, matching mode and any narrower exposed scope, or revoke access if the refresh token was not saved (lines 149–162). Both captures already documented revocation of existing access tokens with matching scope and mode on refresh, connection revocation on code reuse, and Standard-only deauthorization (November lines 137–139, 187, December lines 139–141, 201). Replacing example code and account ID values with placeholders changed no requirement (November lines 131, 199, December lines 131, 213).

Approved in the independent source review.

## S2728 · Using OAuth with Standard accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-oauth.md` → `wiki/sources/source-stripe-connect-oauth-standard-accounts.md` → `raw/stripe-connect-oauth-standard-accounts-2026-12-29.md`.

**For Using OAuth with Standard accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide requires a Standard Connect platform to request `read_write` explicitly. Omission or `read_only` produces an error instead of authorization. Only registered extensions can use the `read_only` default. Since June 2021, platforms using `read_write` cannot connect Standard accounts controlled by another platform, and extensions are unaffected by that restriction. Stripe recommends Connect Onboarding for new platforms (lines 9–13, 44–50). The platform configures redirect URLs and uses the appropriate client ID, including a Sandbox ID for a Sandbox account. The user approves or denies access on Stripe, and the platform checks the returned `state`. Denial returns an error. After approval, the platform exchanges the short-lived, single-use code at `POST /oauth/token` with a matching-mode secret key or restricted key with Connect OAuth **Write** permission. A successful exchange completes the connection and returns `stripe_user_id` for subsequent `Stripe-Account` requests (lines 32–36, 52, 62–64, 74–89, 94–107, 127–133). Platform-created data is visible to the account and accessible to its other connected platforms. User disconnection triggers `account.application.deauthorized` for cleanup. The platform can deauthorize an account with Stripe Dashboard access using `POST /oauth/deauthorize`, with Connect OAuth **Write** required if using a restricted key (lines 24, 137–150).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both November 7 and December 29, 2026 list `scope=read_write` for platforms and retain the June 2021 restriction on Standard accounts controlled by another platform, with extensions unaffected (both dates, lines 11–13, 44–48). November called `read_only` the default without resolving omission. December specifies that only registered extensions can use that default and that platforms omitting `scope` or requesting `read_only` see an error instead of authorization (both dates, line 50). Both retain live or test secret keys for token exchange and platform deauthorization for accounts with Stripe Dashboard access. December additionally documents restricted keys with Connect OAuth **Write** for both operations and matching mode for token exchange (November lines 98–105, 139–150 and December lines 98–105, 139–152). The authorization code and connected account ID substitutions change only the examples (both dates, lines 101 and 147). These edits establish what the guide documents, not when Stripe introduced the behavior.

Approved in the independent source review.

## S2745 · Platform pricing tool

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-platform-pricing.md` → `wiki/sources/source-stripe-connect-platform-pricing-tools.md` → `raw/stripe-connect-platform-pricing-tools-2026-12-29.md`.

**For Platform pricing tool, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 guide, platform Administrators and Connect Pricing Analysts can configure platform-wide schemes in Dashboard Settings > Connect > Platform pricing. Connected accounts cannot view or edit schemes (lines 9, 78–92). Stripe applies an enabled payment scheme when the platform pays Stripe fees, application fees are permitted in the connected account’s country, and the payment specifies neither an application fee nor a transfer amount and avoids multi-capture. Partial captures use the captured amount. Eligible destination charges qualify, but Standard Connect disallows individual schemes and overrides. Standard direct charges are excluded. Custom and Express direct charges require card payments, platform-paid Stripe fees and IC+ pricing (lines 27–55). Explicit invoice or subscription fees override scheme fees (lines 74–76). For Instant Payouts, the platform must control pricing, enable a scheme and set rules per currency for eligible accounts with supported external accounts. Stripe determines eligibility and volume limits when liable for losses. A liable platform manages eligibility and can include other supported countries using local currencies. Stripe refunds the application fee on payout failure. Omitting the Balance API net-of-fees attribute when enabling pricing can break the integration (lines 57–72).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the guide required connected accounts whose losses the platform covered to be in the platform’s country and said different currencies did not apply (lines 59–62). On 2026-12-29, it allows those accounts in other supported countries to receive local-currency Instant Payouts and requires the platform to set separate pricing rules for each currency used (lines 63–66). Both captures assign eligibility management to the liable platform and retain Stripe-determined eligibility and volume limits plus per-currency rules when Stripe bears losses. The December guide adds Dashboard navigation and explicitly repeats the existing platform fee-payer condition for Custom and Express direct card payments under IC+ pricing. Standard direct charges remain excluded. These are clarifications, with no change to the partial-capture example or payment requirements (2026-11-07 lines 9, 27–38, 48–51 and 2026-12-29 lines 9, 27–38, 48–55).

Approved in the independent source review.

## S2747 · Create pricing groups

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-platform-pricing.md` → `wiki/sources/source-stripe-connect-platform-pricing-tools-pricing-groups.md` → `raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-12-29.md`.

**For Create pricing groups, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A platform assigns eligible connected accounts to a pricing group through Dashboard CSV import or Accounts v1 using `groups.payments_pricing`. Accounts v2 does not support pricing groups. Assignments take effect immediately, though CSV import counts can lag a few minutes and exports can lag up to 24 hours. Stripe removes any individual override and applies the group’s scheme. Removing the account later does not restore the override. To retain rates, add them to the scheme first, which affects every group member (Create pricing groups, 2026-12-29 lines 17, 31–44, 48–58, 62–71, 91–101). Individual overrides require the platform to pay Stripe fees and are unavailable for Standard Connect destination charges (Define a custom pricing strategy, 2026-12-29 line 56, and Platform pricing tool, 2026-12-29 line 37).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the guide explained individual overrides and lookup but did not say what happened when a platform grouped an account with an override (lines 9, 31–42, 117). On 2026-12-29, it says Stripe removes the override, applies the group’s scheme and does not restore the override on removal. Preserving rates requires putting them in the scheme beforehand for all group members (lines 40–44). Both captures direct platforms to Accounts v1, exclude Accounts v2 and use `groups.payments_pricing` for assignment. The December guide corrects the Create Account link from Update to Create and revises example IDs without changing the creation endpoint or assignment instructions (2026-11-07 lines 60–80, 85–110, 120–131 and 2026-12-29 lines 66–86, 91–116, 126–137). The captures establish a documentation change without dating a rollout.

Approved in the independent source review.

## S2748 · Define a custom pricing strategy

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-platform-pricing.md` → `wiki/sources/source-stripe-connect-platform-pricing-tools-pricing-schemes.md` → `raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-12-29.md`.

**For Define a custom pricing strategy, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform configures up to 125 ordered rules in the Stripe Dashboard. Once enabled, Stripe applies the first match or the fallback to eligible payments unless the payment explicitly sets `application_fee` or `transfer_data[amount]`. A zero fallback recovers no processing cost on unmatched payments. Rollout time depends on account count. Individual account overrides require the platform to pay Stripe fees, and default changes leave those overrides intact until reverted (Define a custom pricing strategy, December 29, 2026, lines 9–45 and 54–77). Standard Connect platforms using destination charges cannot override pricing for individual connected accounts (Platform pricing tool, December 29, 2026, line 37). Each metadata condition evaluates one key-value pair. If multiple metadata key-value conditions are configured, Stripe evaluates only the first condition. Update PaymentIntent or Charge metadata through the API before capture. Dashboard payment metadata updates do not count. Invoice metadata changes after finalization do not affect the fee (Define a custom pricing strategy, December 29, 2026, lines 145–154).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe documented PaymentIntent and Charge metadata, with one key-value pair per condition, only the first configured metadata condition evaluated and API updates required before capture for payment metadata (lines 119–163). December 29, 2026 retains those limits and adds invoice metadata for invoice payments and subscription metadata for subscription invoice payments. Pricing rules use the invoice metadata available at finalization. Later changes do not affect the fee. The invoice payment condition covers invoices, including subscription invoices, where Stripe Billing creates and manages the underlying PaymentIntent (lines 139–154). The December table also adds card wallet matching for Apple Pay, Google Pay, Link and Samsung Pay. For Terminal `card_present` payments it lists Apple Pay, Google Pay and Samsung Pay. **One of** matches the selected wallets. **Not one of** is unavailable because it would include cards used without a wallet (November 7 lines 130–136, December 29 lines 121–128). Both captures retain the 125-rule limit and first-match selection (November 7 line 31, December 29 line 30). The revised modifier example makes rounding from 1.045 USD to 1.05 USD explicit without changing the result or compounding instruction (November 7 line 172, December 29 line 163).

Approved in the independent source review.

## S2755 · Get started with Platform Tax Reporting

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-platform-tax-reporting-get-started.md` → `raw/stripe-connect-platform-tax-reporting-get-started-2026-12-29.md`.

**For Get started with Platform Tax Reporting, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 non-US private-preview guide, the platform starts after onboarding with connected accounts marked `Will not file` and no reporting volume. It combines its own and Stripe data outside Stripe if using both, aggregates seller totals by quarter, leaves inactive quarters blank and imports the CSV from the target region’s Tax forms tab. Dashboard validation sets each account to `Ready`, `Needs attention` or `Will not file` and carries the status into future exports. This does not establish filing completion (lines 9–34). Stripe excludes Poland from DAC-7 seller support. For EU, UK and Canadian immovable property rentals, the guide gives no general threshold but excludes entity sellers exceeding 2,000 rentals of the same listing in the EU or 2,000 relevant rental services per listing in the UK and Canada during the reporting period. Verify exclusions with a qualified tax advisor to avoid underreporting and potential penalties (lines 15, 103–112, 116–118, 125–127).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 private-preview guide included Poland in DAC-7 seller support and described immovable property rental limits of EUR 2,000 or less in the EU and UK and CAD 2,000 or less in Canada (lines 106, 113, 119, 128). December 29, 2026 expressly excludes Poland and gives no general rental threshold, excluding entity sellers only when they exceed 2,000 rentals of the same listing in the EU or 2,000 relevant rental services per listing in the UK and Canada during the reporting period (lines 105, 112, 118, 127). The Australian table changes `au_services_fees_q1` to `au_service_fees_q1` while retaining the same definition of withheld fees and commissions including GST (November line 60 and December line 59). Both captures retain regional CSV validation, Australian half-year quarters with AUD decimals allowed and non-Australian annual quarters with whole units. The H2 2024 example is unchanged (November lines 31–35, 45–51, 65–67 and December lines 30–34, 44–50, 64–66).

Approved in the independent source review.

## S2759 · Required verification information

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-onboarding.md` → `wiki/sources/source-stripe-connect-required-verification-information.md` → `raw/stripe-connect-required-verification-information-2026-12-29.md`.

**For Required verification information, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, the user selects a setup and the documentation agent validates it before looking up what the connected account must provide now and later. The agent starts with Accounts v1 or v2, recommends v2 and checks the platform and account countries, Dashboard type, service agreement, business type and at least one compatible capability. A recipient agreement forces `transfers` and removes all other capabilities except `crypto_transfers`, which may also be available in rare cases. Under v1, selecting `crypto_transfers` also adds `transfers`. Under v2, only capabilities on the v2 support list remain. The agent validates comparison setups independently and checks website and MCC restrictions. A successful lookup describes requirements for that configuration without establishing live account eligibility or completed verification. Transport and build failures are retryable (lines 7–11, 98–127, 137–155, 269–286). The guide reports a hold on incoming payments if information is not provided by the applicable settlement-reserve threshold or is not verified by the corresponding `verified_` threshold. A limit of zero or less means immediate enforcement. When both time and amount limits apply to the same impact, either triggers it. A reserve alone does not pause payouts (lines 318–343).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s Connect lookup instructions grouped impacts with identical thresholds and listed capability, payment and payout limits for missing and unverified information (lines 318–338). On December 29, 2026, the instructions added `settlement_reserve_limit_amount`, `settlement_reserve_limit_time`, `verified_settlement_reserve_limit_amount` and `verified_settlement_reserve_limit_time`. Only pauses with identical thresholds can be grouped. Report an incoming-payment hold separately because a reserve alone does not pause payouts (lines 318–343). Both captures treat limits of zero or less as immediate and join time and amount limits for the same impact with `or`. The pause example stayed the same (November 7, lines 334–337, December 29, lines 338–342). This documents a rendering change without establishing when reserve enforcement began.

Approved in the independent source review.

## S2761 · Risk and liability management with Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-risk-management.md` → `raw/stripe-connect-risk-management-2026-12-29.md`.

**For Risk and liability management with Connect, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs the platform to choose who bears connected-account losses. Direct-charge refunds and chargebacks affect the connected account. Indirect-charge refunds and chargebacks affect the platform, which always bears its own negative balances and should assign responsibility to itself for indirect charges (lines 9–18, 24–26). Regardless of liability, Stripe first attempts external collection only if automatic debiting is enabled. Check `payments.debit_negative_balances` because it defaults to off for most accounts where the platform collects requirements, including Custom accounts, and can default to on where Stripe bears losses. An attempt does not guarantee recovery. If the platform bears connected-account losses and the balance remains negative for 180 days, Stripe transfers platform reserve funds to cover it (lines 20–22).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described external collection without an enablement condition (line 20). On December 29, 2026, Stripe specifies that automatic debiting must be enabled for the initial collection attempt regardless of loss responsibility. Check `payments.debit_negative_balances` because most accounts where the platform collects requirements, including Custom accounts, default to off, while Stripe-liable accounts can default to on (line 20). November described Express Dashboard access with Stripe responsibility for negative balances as a public preview and instructed platforms to configure the preview API version `2026-10-28.preview` in their Stripe SDK when creating connected accounts with that combination (lines 32–34, 42). December retains that Dashboard option but drops the notice and API version instruction, which does not establish a release or a replacement version (lines 28–38). Both captures retain direct-charge effects on connected accounts, indirect-charge effects on the platform and reserve coverage after 180 days of a negative connected-account balance when the platform is liable (lines 13–26 in both). The fraud examples were reformatted without changing their meaning (November lines 70–71, December line 66).

Approved in the independent source review.

## S2768 · Introduction to SaaS platforms and marketplaces with Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-saas-platforms-and-marketplaces.md` → `raw/stripe-connect-saas-platforms-and-marketplaces-2026-12-29.md`.

**For Introduction to SaaS platforms and marketplaces with Connect, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 Connect guide, SaaS connected accounts can collect customer payments directly and usually act as merchant of record. The SaaS platform pays no Connect-related fees if Stripe sets payment pricing and charges connected accounts directly, and can cover negative balances itself or choose Stripe Managed Risk (lines 15–20). A marketplace platform receives and distributes payments, can split funds among connected accounts and usually acts as merchant of record. It must cover connected accounts’ negative balances, while paying Stripe’s fees is recommended (lines 44–50, 78–84, 95–97). Neither model’s illustrated charge type establishes the merchant of record for a transaction. Consult the merchant-of-record guide for configuration (lines 71–76).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Connect guide described SaaS connected accounts as merchant of record and listed both models’ roles categorically in the table, though the marketplace prose already qualified the platform’s role as usual (lines 17, 46, 75–80). On December 29, 2026, it describes both roles as typical and explicitly says charge type does not determine the merchant of record (lines 17, 46, 71–76). Both captures retain direct SaaS payments, marketplace-controlled distributions, the SaaS fee exemption when Stripe sets pricing and charges connected accounts directly, and mandatory marketplace responsibility for negative balances versus a SaaS choice of platform or Stripe (November lines 84–92, 103–105 and December lines 78–84, 95–97). Removing the Rocket Rides marketplace demo changed the example navigation without adding an integration requirement (November lines 69–73 and December lines 67–71).

Approved in the independent source review.

## S2772 · Collect application fees

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-payments.md` → `wiki/sources/source-stripe-connect-saas-tasks-app-fees.md` → `raw/stripe-connect-saas-tasks-app-fees-2026-12-29.md`.

**For Collect application fees, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A SaaS platform can charge its connected accounts per transaction. Only platforms responsible for Stripe fees can use the Dashboard Platform Pricing Tool. A fee on a `PaymentIntent` overrides its rules. Set `application_fee_amount` above zero and below the charge amount. Stripe caps collection at the captured amount and charges no additional fee on the application fee itself. Platforms outside Brazil cannot collect these fees through Stripe from Brazilian connected accounts. Direct-charge collection and reporting depend on pricing and fee responsibility. Stripe creates direct-charge `ApplicationFee` objects asynchronously by default and emits `application_fee.created`. Expanding `application_fee` at charge creation makes creation synchronous and adds latency (December 29, 2026, lines 9–31). Stripe normally deducts fees before settlement. In the gross settlement private preview, Stripe settles the full amount and bills later, risking nonpayment. Both parties must be in the US or Canada, the connected account must use Accounts v2 with merchant and customer configurations, and the platform must charge application fees, network cost passthrough fees or Stripe passthrough fees (lines 33–55). Schedule Dashboard activation at least one day ahead for midnight UTC. For a `FeeConfigScheme`, set `collection_timing=end_of_billing_window`. `starts_at` must be a future midnight UTC except on first enabling this timing for an account without network cost passthrough. Automatic debit uses US ACH or Canadian ACSS. Stripe invoices if the bank account is missing or debit fails. Billing follows UTC calendar months regardless of start date (lines 65–118, 124–126).

PASS · Q1 covers per-transaction application fees charged by a SaaS platform to connected accounts. The December 29, 2026 capture supports the pricing tool restriction, PaymentIntent override, fee limits, Brazil restriction and direct-charge reporting and creation behavior at lines 9–31. Lines 33–55 establish default net settlement, the gross settlement private preview, eligibility and nonpayment risk. Lines 65–118 and 124–126 support the Dashboard and API timing rules, first-use exception, automatic debit methods, invoice fallback and monthly billing. The answer correctly distinguishes documented settlement behavior from guaranteed fee recovery.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 guide linked to unversioned FeeConfigScheme references and showed `2026-10-28.preview` in the Accounts v2 automatic-debit example (lines 67, 82, 99–109). The December 29, 2026 guide adds `api-version=preview` to both links and shows `2026-12-16.preview` in that example (lines 67, 82, 99–109). The examples replace `{{CONNECTEDACCOUNT_ID}}` with `{{CONNECTED_ACCOUNT_ID}}` and `pm_xxxx` with `{{PAYMENT_METHOD_ID}}` (both dates, lines 91, 109). These edits establish no new version requirement or rollout. Both guides restrict the pricing tool to platforms responsible for Stripe fees and require a positive fee below the charge amount, capped at capture. Both retain the US or Canada, qualifying platform fee and dual-configuration Accounts v2 requirements for the gross settlement private preview, along with the future-midnight UTC API rule and its first-use exception for accounts without network cost passthrough (both dates, lines 11–22, 39–51, 78–86).

PASS · Q2 compares the FeeConfigScheme references and Accounts v2 automatic-debit example. November 7, 2026 lines 67, 82 and 104 show unversioned links and `2026-10-28.preview`. December 29, 2026 lines 67, 82 and 104 show preview query parameters and `2026-12-16.preview`. Lines 91 and 109 in both captures confirm the exact placeholder substitutions. Both dates at lines 11–22, 39–51 and 78–86 support unchanged pricing restrictions, fee limits, gross settlement eligibility and activation timing, including the API exception. The example changes establish no new version requirement or rollout.

## S2782 · Set merchant category codes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-setting-mcc.md` → `raw/stripe-connect-setting-mcc-2026-12-29.md`.

**For Set merchant category codes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe automatically assigns each connected account one MCC, usually from its industry. Stripe sets it during onboarding for accounts where Stripe collects updated information for due or changed requirements or that use Stripe-hosted onboarding. A platform can set the MCC when creating or updating an account it controls, subject to Stripe verifying the industry match. Contact Stripe to use a restricted code. If Stripe corrects an inaccurate MCC after review, whoever originally assigned it, Stripe notifies the platform through `v2.core.account[configuration.merchant].updated` for Accounts v2 or `account.updated` for v1. The platform then gets an error if it tries to change that code. The examples show updates only, with v2 using `2026-12-16.preview` (December 29, 2026, lines 11–25, 27–51 and 55).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the capture ended after requiring contact with Stripe for restricted MCCs (lines 53–55). On December 29, 2026, readers can also look up categories, codes and restrictions, including separate US and non-US government-owned lottery entries (lines 53–59, 199–200 and 346). Both captures retain automatic assignment, manual setting on accounts the platform controls, Stripe verification and the prohibition on changing a Stripe-corrected MCC (both dates, lines 11–25). Only the examples change the v2 header from `2026-10-28.preview` to `2026-12-16.preview` and the v1 and v2 account placeholder from `{{CONNECTEDACCOUNT_ID}}` to `{{CONNECTED_ACCOUNT_ID}}`. Neither change establishes a new integration requirement (both dates, lines 30–32 and 48–50).

Approved in the independent source review.

## S2791 · Account management

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-account-management.md` → `raw/stripe-connect-supported-embedded-components-account-management-2026-12-29.md`.

**For Account management, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform enables `account_management` in an Account Session and renders `account-management` through Connect.js. Connected accounts can edit details according to their country, business type, capabilities and service agreement. The component collects `currently_due` requirements and can include `eventually_due` and future requirements. Embedded `only` limits collection to matching outstanding requirements, while `exclude` hides fields without waiving KYC obligations. Express accounts need country and capabilities set before excluding `business_type` (December 29, 2026, lines 9–53, 71–121). External account collection defaults to enabled and requires Stripe user authentication unless the platform sets `disable_stripe_user_authentication` to true for an eligible account. Only an `application` requirements collector permits that setting. For a `stripe` collector the flag defaults to false regardless of collection. The demo note separately describes production Custom accounts without Stripe Dashboard access as requiring no user authentication. Stripe recommends 2FA or equivalent protection and warns of platform liability for unrepaid negative balances on configurations supporting the opt-out (lines 13, 55–69). Account Sessions v2 is in private preview, and `manage_payout_methods` appears in its example (lines 85–105). A section-open event supports analytics only and does not confirm an edit (lines 138–150).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe said both flags defaulted to false for `controller.requirement_collection=stripe`. On December 29, 2026, Stripe specifies that `disable_stripe_user_authentication` defaults to false regardless of external account collection for a `stripe` collector, without repeating the exception to the general enabled default for external account collection. The platform can still set the opt-out to true only for an `application` collector. December identifies both Accounts v1 `controller.requirement_collection` and Accounts v2 `defaults.responsibilities.requirements_collector` (November lines 57–70 and December lines 57–69). Both captures enable `account_management` in v1. December adds a private preview Account Sessions v2 example using `2026-12-16.preview` and `manage_payout_methods`, while its create link specifies `2026-11-18.preview`. The v1 account ID placeholder edit adds no requirement (November lines 72–81 and December lines 71–105). December’s HTML + JS type replaces `future_requirements` with optional `futureRequirements` and marks `requirements` optional. The JavaScript example already used camel case, and React still disallows changing `collectionOptions` after initial render (November lines 94–111 and December lines 118–135).

Approved in the independent source review.

## S2797 · Business profile management

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-business-profile-management.md` → `raw/stripe-connect-supported-embedded-components-business-profile-management-2026-12-29.md`.

**For Business profile management, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide lets connected accounts create a Stripe profile from editable suggestions or edit an existing profile on the platform’s website. The platform needs component private-preview approval and controls for that account. Without controls, Stripe rejects Account Session creation even with approval (lines 7–11, 89–95). The examples use a beta server SDK and preview client packages. The platform enables `business_profile_management` in an Account Session, initializes Connect.js and renders the component. V2 has a separate private-preview access request (lines 13, 17–53). The demo differs from live use and the production authentication exemption described applies to connected accounts without Stripe Dashboard access (line 15). After a save, the optional callback receives the saved profile’s network ID in `id` and `created` or `updated` in `action` (lines 79–87).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 showed only Account Sessions v1 with `2026-10-28.preview` (lines 15–25). December 29, 2026 updates the v1 example to `2026-12-16.preview`, keeps the required preview header with `embedded_connect_beta=v2` and adds a separately gated private-preview v2 example using `2026-12-16.preview` (lines 17–49). These examples establish no mandatory migration. December newly explains that the demo differs from live use and that connected accounts without Stripe Dashboard access require no user authentication in production (line 15). Both captures retain component private-preview approval, platform controls, the example SDK prerequisites and the optional post-save notification with profile network ID and action (November lines 9–13, 29, 57–67 and December lines 9–13, 53, 81–91).

Approved in the independent source review.

## S2815 · Payment details

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-payment-details.md` → `raw/stripe-connect-supported-embedded-components-payment-details-2026-12-29.md`.

**For Payment details, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform enables `components.payment_details` and supplies a connected-account payment ID. Without an ID the overlay renders nothing. Direct charges show full details and allow enabled refund, dispute and capture actions. For destination charges and separate charges and transfers, pass the connected account’s associated charge ID for a normally limited transfer view (2026-12-29 lines 13–17, 23–33, 64–79, 145–157). For destination charges with `on_behalf_of` set to that account, the platform can enable destination management and refund and dispute permissions through v1 features or private-preview v2 scopes. Both examples disable destination management. Enabling it limits filtering and exports (lines 36–62, 81–111). Component refunds reverse destination transfers automatically but never refund application fees. Stripe debits the platform for all destination disputes and fees. If challenging, wait and reverse only on loss because repayment after an early reversal can fail (lines 113–137).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the platform configured `components.payment_details.features`, including `destination_on_behalf_of_charge_management`, `refund_management` and `dispute_management` for eligible destination charges (lines 21–31, 51–67). On 2026-12-29 that remains the v1 path. The guide adds private-preview Account Sessions v2 with top-level `manage_destination_on_behalf_of_charges`, `manage_refund_payments` and `manage_payment_disputes` scopes for the same actions when `on_behalf_of` identifies the connected account (lines 21–62, 81–111). The v2 creation link specifies `2026-11-18.preview` while the example sends `2026-12-16.preview` (lines 40, 47). The v1 placeholder rename changes no requirement. Both dates retain the connected-account charge ID rule, automatic destination transfer reversal on refund, unrefunded application fees and platform liability for destination disputes (2026-11-07 lines 49, 69–77 and 2026-12-29 lines 79, 113–121).

Approved in the independent source review.

## S2816 · Payment method settings

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-payment-method-settings.md` → `raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-12-29.md`.

**For Payment method settings, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform enables `payment_method_settings` in an Account Session using v1 or private-preview v2 and renders the component after initializing ConnectJS. Connected accounts can override on and off defaults, but blocked methods are hidden. The component collects any additional compliance data before a capability request. Automatic checkout application requires dynamic payment methods, and Stripe selects eligible methods per transaction in Checkout and Payment Element (2026-12-29 lines 63–67, 81–128). Stripe authentication is required by default, including omission or `null`. The platform can disable it only when `defaults.responsibilities.requirements_collector` for Accounts v2 or `controller.requirement_collection` for Accounts v1 is `application`. The demo’s production example concerns Custom accounts without Dashboard access. Stripe recommends 2FA or equivalent and assigns the platform liability for unpaid negative balances in supported configurations such as Custom (2026-12-29 lines 11, 69–79).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the authentication rule named `controller.requirement_collection` and the integration showed only Account Sessions v1. On 2026-12-29 the guide labels that field Accounts v1 and adds `defaults.responsibilities.requirements_collector` for Accounts v2. Both require `application` to disable Stripe authentication, and omission or `null` still requires authentication. The new Account Sessions v2 route is in private preview. Its creation link uses `2026-11-18.preview` while the sample header uses `2026-12-16.preview`. The v1 placeholder rename leaves component enablement unchanged (2026-11-07 lines 69–100, 2026-12-29 lines 69–122). The platform defaults paragraph drops the API reference and retains the Dashboard, without establishing removal of API support. Connected accounts can still override on and off defaults, blocked methods remain hidden, and dynamic payment methods remain necessary to apply preferences automatically (2026-11-07 lines 63–67, 102–106, 2026-12-29 lines 63–67, 124–128).

Approved in the independent source review.

## S2823 · Reporting chart

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-reporting-chart.md` → `raw/stripe-connect-supported-embedded-components-reporting-chart-2026-12-29.md`.

**For Reporting chart, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform enables `reporting_chart` in the connected account’s Account Session using v1 or, with private-preview access, v2. After initializing ConnectJS, it renders `reporting-chart` and selects `net_volume` or `gross_volume`. The connected account sees amounts converted to its default currency. The demo differs from live use, and the production example waives user authentication for Custom accounts without Stripe Dashboard access (2026-12-29 lines 9–46, 54–74). UTC grouping applies, and sparse data can shorten the displayed range within the requested bounds (lines 52, 75–77).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the platform was shown how to enable `reporting_chart` through v1 alone (lines 15–24). On 2026-12-29 the guide retained v1 and documented the same enablement through private-preview v2 with an access request. The v2 creation link specifies `2026-11-18.preview` and the curl header uses `2026-12-16.preview` (lines 15–46). The revised account ID placeholder, month literal `08` to `8` and escaped table separators introduce no new requirements. Both captures require `net_volume` or `gross_volume` and retain UTC grouping, optional date bounds and a `200px` minimum for explicit height (2026-11-07 lines 26–66, 2026-12-29 lines 48–88).

Approved in the independent source review.

## S2886 · Create and manage records

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-custom-objects.md` → `wiki/sources/source-stripe-custom-objects-records.md` → `raw/stripe-custom-objects-records-2026-12-29.md`.

**For Create and manage records, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Callers can create, retrieve, update, list and permanently delete Stripe custom object records through the API or generated SDK. Search uses the API. Restricted keys need Object Records Read for retrieval, listing and search, or Write for mutations. Direct requests require `Stripe-Version` of `2026-10-28.preview` or later and, except for Delete, `Stripe-Custom-Object-Versions` (December 29, 2026, lines 9–24). Set `apiVersion` on every generated Node.js SDK call, including `del`. Send a key for Create, Update and Delete even though the curl examples omit it. Retry with the same key, identical parameters and the same definition version for the object in the path if originally supplied. The SDK handles automatic key reuse. Application code managing retries must pass the same `idempotencyKey` from the first call onward. A same-key Delete retry returns the original response with `id` and `object`. New requests for the deleted record return `not_found` (lines 30–45, 89–110, 115, 146–151).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe said Create lacked idempotency support and warned of duplicates. It described later requests for deleted records as returning `not_found` (lines 100, 145). On December 29, 2026, Stripe directs callers to key Create, Update and Delete and retry with identical parameters, the same key and the same object definition version if supplied. It distinguishes same-key Delete replay from new requests that return `not_found` and explains automatic SDK key reuse versus caller-supplied `idempotencyKey` for application retries (lines 105, 151). November's Node.js example set `apiVersion` on the client and `maxNetworkRetries` to zero. December explicitly requires per-call `apiVersion` and extends the empty parameters instruction from `retrieve` and `list` to `del`. Removing the retry setting from the example establishes no new retry limit (November lines 110–120, 142–145 and December lines 115–125, 144–151). Both retain the direct API minimum `2026-10-28.preview` and exempt only Delete from the definition header (line 24 in both). The revised curl syntax and customer ID placeholder are example edits (November lines 30–43 and December lines 30–46).

Approved in the independent source review.

## S2898 · Stripe Console

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dashboard.md` → `wiki/sources/source-stripe-dashboard-console.md` → `raw/stripe-dashboard-console-2026-12-29.md`.

**For Stripe Console, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs users with eligible Stripe accounts to sign in to the Dashboard and open Console in public preview (lines 11–13). Users can request structured, sourced answers, investigate potential causes and take actions such as retrying failed payments or issuing refunds (lines 35–41). Always verify AI responses because they can contain mistakes. The recovery example illustrates selecting recoverable payments for retry and does not establish successful collection (lines 25 and 54–58).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, readers were instructed to join the private-preview waitlist by email, with a sample registration request (lines 11–23). On December 29, 2026, the guide instead directs users with eligible Stripe accounts to sign in to the Dashboard and open Console in public preview (lines 11–13). Both captures retain the same verification warning, diagnostic and action guidance, and general and Connect examples (November 7, lines 25–106 and December 29, lines 15–96). The access instructions changed, with no documented change to those workflows.

Approved in the independent source review.

## S2899 · Stripe Dashboard mobile app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dashboard.md` → `wiki/sources/source-stripe-dashboard-mobile.md` → `raw/stripe-dashboard-mobile-2026-12-29.md`.

**For Stripe Dashboard mobile app, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, Stripe users with an active account, two-factor authentication and a verified phone number can use the Dashboard app for live-mode tasks. Connected accounts need full Dashboard access. Support specialists cannot sign in, and View only users cannot create payments, refunds or payouts (lines 17–37). Users authorized to accept payments can use manual card entry, basic invoices or Tap to Pay on iOS and Android, subject to country support for contactless payments. Payment Links including QR codes and subscriptions are iOS-only. Stripe recommends the Terminal app when staff need dedicated in-person collection with more payment methods and no exposure of broader business data (lines 83–110).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Dashboard guide went directly from the payment capability table to the acceptance steps (lines 112–134). On December 29, 2026, it added advice to use the Terminal app for dedicated in-person collection with more payment methods and without exposing broader business data (lines 83–106). Both captures retain Tap to Pay and manual card entry on iOS and Android, iOS-only Payment Links and subscriptions, and the same role, contactless country support, two-factor authentication and phone verification checks. The added recommendation establishes neither a new Dashboard requirement nor a product launch.

Approved in the independent source review.

## S2900 · Perform searches in the Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dashboard.md` → `wiki/sources/source-stripe-dashboard-search.md` → `raw/stripe-dashboard-search-2026-12-29.md`.

**For Perform searches in the Dashboard, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A Dashboard user can enter search terms and use `is:` to restrict matches by object type or state. With combined account search available, `is:account` or `is:accounts` matches connected accounts, non-guest customers and Global Payouts recipients. Otherwise it matches connected accounts only. Use `is:customer` to include guest customers, `is:connected_account` for connected accounts alone or `is:recipient` for Global Payouts recipients. Organization team members search all accounts they can access by default and can limit results to the account they are viewing. Top matches appear immediately, and Enter or **View all results** opens grouped matches (December 29, 2026, lines 13, 68–80, 96, 135–137).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 described `is:account` as matching a connected account and left guest coverage unspecified for `is:customer` (lines 68–79). December 29, 2026 explicitly accepts singular and plural object types. The plural example illustrates that rule. The revised account definition includes non-guest customers and Global Payouts recipients alongside connected accounts when combined account search is available, retaining connected accounts alone otherwise. December also specifies that `is:customer` includes guests and lists `is:connected_account` and `is:recipient` separately (lines 68–80, 96). Neither capture changes the default organization scope of all accessible accounts or the option to limit a search to the account being viewed (November lines 133–135, December lines 135–137). The documentation does not establish a rollout date.

Approved in the independent source review.

## S2917 · Query Connect analytical data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-analytics.md` → `wiki/sources/source-stripe-data-connect-analytical-data-financial-summary.md` → `raw/stripe-data-connect-analytical-data-financial-summary-2026-12-29.md`.

**For Query Connect analytical data, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A platform analyst can query `account_financial_summary_hourly` across all connected accounts and charge flows regardless of fee responsibility. The December 29, 2026 guide documents hourly metric rows from January 1, 2024, with approximately T-1 day freshness. The example groups by activity creation month, connected account and currency for margin analysis. Uncomment the `WHERE` filter to select one account. The Stripe-fee comment limits that measure to platform-billed fees, while the schema lists both payer values, so the guide does not establish which connected-account-billed fee rows are available (lines 7–23, 27–32, 57–59, 77–81 and 102–105).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the prose described an hourly pivot for one connected account. On December 29, 2026, it correctly describes the same monthly pivot across connected accounts and the optional single-account filter. The hourly table grain, January 1, 2024 coverage start and approximately T-1 day freshness stayed the same (both captures, lines 19–32 and 77–81). The documented dimensions changed from `connected_account_merchant_country` and `fee_payer` to `connected_account_country` and `fees_payer`, with unchanged meanings. Both additional SQL examples updated the country field. The category reference now prints underscores, aligning labels such as `PAY_OUT` and `STRIPE_FEE` with the existing SQL (both captures, lines 49–75, 96, 102, 146–149, 155–189, 211 and 229). Neither capture establishes a new query requirement or runtime cutover.

Approved in the independent source review.

## S2918 · Query connected account data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-analytics.md` → `wiki/sources/source-stripe-data-connect-analytical-data-merchants.md` → `raw/stripe-data-connect-analytical-data-merchants-2026-12-29.md`.

**For Query connected account data, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A platform can query `connect_merchants` for current status and lifecycle dates across active and disconnected relationships involving all v1 `Accounts` and v2 `Accounts` with the `merchant` configuration. Stripe documents one row per `connected_account_merchant_id` and approximately T-1 day freshness. Only controlling platforms can see legal entity type and behavior fields, and the segmentation example selects active connections only (December 29, 2026, lines 7–23, 60–62, 81–93, 179–197). For milestone comparisons, use the latest applicable coverage start because earlier `NULL` values indicate missing history. Onboarding completion starts in May 2025, full payment capability enablement in December 2025 and most recent onboarding step in April 2026. Completing onboarding alone doesn’t establish payment readiness (lines 25–31, 111–114).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the `connect_merchants` schema and segmentation SQL used `connect_controller_losses_payments` and `connect_controller_requirement_collection`, but the SQL used `connect_controller_fees_payer` and `connect_controller_dashboard_type` where the schema listed `responsibilities_fee_collector` and `dashboard` (lines 84–103, 189–207). On December 29, 2026, both schema and SQL use `responsibilities_losses_collector` and `responsibilities_requirement_collector`, and the SQL now matches the existing fee and Dashboard names (lines 84–93, 179–197). Both captures limit behavior fields to controlling platforms and filter the example to active connections. These edits resolve the documented mismatch without establishing a live migration or a new access requirement.

Approved in the independent source review.

## S2923 · Real-time sync to Postgres

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-data-pipeline.md` → `wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres.md` → `raw/stripe-data-data-pipeline-real-time-sync-to-postgres-2026-12-29.md`.

**For Real-time sync to Postgres, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You prepare and connect your Postgres database and select individual tables in the Dashboard. Stripe Data Pipeline maintains a queryable copy of public Stripe API resources with list endpoints, excluding singletons such as `Balance` (December 29, 2026, lines 9–25). Changes generally appear within a few seconds, but timing varies with volume and rows can temporarily show an earlier state during public preview. Only updates, including status changes, to `payment_intents`, `invoice_items`, `setup_intents`, `identity_verification_sessions`, `topups`, `quotes` and `climate_orders`, and creates in `checkout_sessions`, can take up to 10 minutes. Other changes sync in real time (lines 9 and 27–34).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described the webhook user's responsibility to build and maintain a data store within its comparison with Data Pipeline (line 11). On December 29, 2026, Stripe gave that responsibility its own sentence (line 11). Neither the requirement nor the examples changed. Both guides describe Data Pipeline maintaining the Postgres copy, Dashboard selection of listable public API resources, typical sync within a few seconds subject to volume and temporary preview staleness, and the same public-preview delay of up to 10 minutes for updates to seven specified tables and creates in `checkout_sessions` (November 7 and December 29, lines 9–21 and 27–34).

Approved in the independent source review.

## S2970 · Visa compliance disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-visa-compliance.md` → `raw/stripe-disputes-api-visa-compliance-2026-12-29.md`.

**For Visa compliance disputes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A business facing a Visa compliance dispute can use Stripe’s close API to accept an irreversible loss without the 500 USD Visa network fee. To contest it through the update API, set `evidence.enhanced_evidence.visa_compliance.fee_acknowledged` to `true` when submitting evidence or Stripe returns an error and does not submit it. Stripe withdraws 500 USD or local equivalent in addition to applicable Stripe dispute fees, typically within 1–2 days after submission, and refunds the network fee if you win. The `fee_acknowledged` status confirms acknowledgment only (2026-12-29, lines 9–13, 44–56, 74 and 100).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the identification list displayed `payment_method_details.case_type` while the linked anchor and JSON example already placed `case_type` under `card` (lines 23 and 33–38). On 2026-12-29, the list explicitly showed `payment_method_details.card.case_type` equal to `compliance`, matching the unchanged anchor and example (lines 23 and 33–38). This clarifies the displayed path without establishing an API migration. Both dates retain the alternative indicators, irreversible closure without the Visa network fee, and mandatory fee acknowledgment for evidence submission (lines 21–25, 44–56 and 100 in both captures).

Approved in the independent source review.

## S2971 · Manage disputes through pre-arbitration and arbitration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-arbitration.md` → `raw/stripe-disputes-arbitration-2026-12-29.md`.

**For Manage disputes through pre-arbitration and arbitration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide lets eligible businesses enable manual appeals. For indirect Connect charges, even with `on_behalf_of`, only the platform handles appeals. For direct charges, connected accounts use the full Dashboard or API, excluding Express and embedded components. Platforms can use the connected account’s full Dashboard or call the API with both accounts enabled and the connected account ID in `Stripe-Account` (lines 17–32). Visa non-fraud and Mastercard give the business 20 days to answer issuer pre-arbitration and the issuer 10 or 15 days respectively to escalate. For Visa fraud, the initial response counts as pre-arbitration and the business has 7 days after rejection to escalate. Missing the applicable window implies liability for that party (lines 34–41). Check `appeal_needs_response` and `evidence_details.due_by`. Submit a nonempty `evidence.appeal.card.reason_for_filing` using any GA API version or an SDK targeting `2026-10-28.endive` or later. Evidence updates submit immediately unless `submit=false`. Submission makes appeal evidence read-only and moves the dispute to `appeal_under_review`. Closing instead while awaiting an appeal irreversibly marks it `lost` (lines 59–125). Stripe’s appeal fee is nonrefundable and network fees can exceed the transaction amount, including technical violation fees even on a win (lines 43–57).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Dashboard testers entered `losing_evidence_for_appeal` in Additional information and `winning_evidence` or `losing_evidence` in the appeal explanation (lines 136–155). On December 29, 2026, the Dashboard instructions use Select test outcome at review for Simulate appeal and at appeal for Simulate win or Simulate loss (lines 134–141, 156–166). Both captures retain the API eligibility value in `evidence.uncategorized_text` and the win or loss values in `evidence.appeal.card.reason_for_filing`. December adds a separate test example using a disputed test payment, `evidence.uncategorized_text=losing_evidence_for_immediate_appeal` and `submit=true` on the initial response to simulate issuer rejection and automatic submission into `appeal_under_review` (lines 143–154). This documents a simulation. Manual eligibility, network deadlines and API submission requirements remain unchanged (November 7 lines 17–43, 81–123 and December 29 lines 17–41, 79–121).

Approved in the independent source review.

## S2973 · Dispute reason code categories

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-categories.md` → `raw/stripe-disputes-categories-2026-12-29.md`.

**For Dispute reason code categories, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Under the 2026-12-29 guide, the business responding through the Dashboard or API matches the dispute reason to the payment method and selects evidence for the product type. For cards, the network reason code appears on the Dispute object. Instant Bank Payments use `debit_not_authorized` with an ACH return code and separate evidence guidance (lines 9–13, 104–122, 141–145). If you believe the payment was fraudulent, accept the dispute. When challenging fraud, provide the marked Compelling Evidence and, if the dispute qualifies for Visa CE 3.0, the required evidence marked on the response form. Visa accepts no evidence for `10.5` (lines 236, 248–259). Evidence does not guarantee a win. If you contest a Visa compliance dispute, Stripe charges an additional network fee and refunds that fee if you win (lines 530–532).

PASS · Q1 concerns the business responding to a dispute. It uses the Dashboard or API and selects evidence by payment method, claim and product type. Card network codes appear on the Dispute object. Instant Bank Payments use `debit_not_authorized` with an underlying ACH return code and separate evidence guidance. The fraud instructions distinguish acceptance, Compelling Evidence and required evidence for qualifying Visa CE 3.0 disputes. Visa 10.5 cannot be challenged. Evidence does not guarantee success. Stripe refunds the additional Visa compliance network fee if the business wins. December lines 9–13, 104–122, 141–145, 236, 248–259 and 530–532 support the answer.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Stripe advised businesses that believed a payment was fraudulent to accept the dispute or decline to challenge it. For challenges, it pointed to Visa Compelling Evidence. On 2026-12-29, it directs those businesses to accept and explicitly distinguishes the table’s Compelling Evidence badges from required response-form evidence for qualifying Visa CE 3.0 disputes. Both captures exclude challenges to Visa `10.5` (November lines 478, 492–498, December lines 236, 250–259). For Visa compliance disputes, November specified 500 USD or local equivalent and December omits the amount. Both charge a network fee on contesting in addition to applicable dispute fees and refund the network fee on winning (November lines 991–993, December lines 530–532). The revised offline nonreceipt example compares the disputed amount with undelivered services instead of shipments. It adds no general evidence requirement (November line 703, December line 363).

PASS · Q2 concerns changes to dispute response guidance. December directs businesses that believe a payment was fraudulent to accept the dispute and adds explicit instructions for qualifying Visa CE 3.0 evidence. November also offered declining to challenge and referred to Visa Compelling Evidence. Both exclude Visa 10.5 challenges. December omits November’s 500 USD or local equivalent network fee amount while retaining the contesting charge and refund on winning. The offline nonreceipt example changes from shipments to services without creating a general requirement. November lines 478, 492–498, 703 and 991–993 and December lines 236, 250–259, 363 and 530–532 support the comparison.

## S2976 · How disputes work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-how-disputes-work.md` → `raw/stripe-disputes-how-disputes-work-2026-12-29.md`.

**For How disputes work, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Under the 2026-12-29 guide, a customer questions a card payment with the issuer, which can open a dispute without a prior warning or inquiry. Stripe debits the business’s balance for the disputed amount and any applicable received fee. The business can’t issue a separate refund while the dispute is open. Check the actual deadline, usually 7–21 days after opening, and either accept irrevocably or submit claim-specific evidence if permitted, even after a reported withdrawal. Some disputes can open as `lost` without a response opportunity (lines 9–22, 72–88, 105–119). The issuer decides the initial outcome. Stripe credits the disputed amount on a win and makes no second debit on a loss. Only businesses with appeals enabled and eligible disputes might pursue an appeal, subject to network and reason, a separate deadline, a nonrefundable Stripe fee and possible network fees. A late withdrawal is separate, and rare issuer-driven late wins are unpredictable (lines 136–151).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the guide called the issuer’s decision final and ruled out arbitration through Stripe. On 2026-12-29, it describes possible appeals for enabled businesses with eligible disputes, with a separate deadline, a nonrefundable Stripe fee and possible network fees. Both describe rare issuer-driven late wins (November lines 186–196, December lines 136–151). The usual 7–21-day response and 60–75-day issuer review windows remain, but December ties 2–3 months to the initial decision and explicitly bars evidence after acceptance (November lines 103–109, December lines 80–86). November described a countered fee with Mexico and Japan exceptions. December retains those exceptions for a possible manual fee, refundable on a win, and describes Smart Disputes charging a percentage on a win instead of the manual fee. Automatic submission at the deadline requires enabled auto-respond and a qualifying dispute (November lines 126–136, December lines 90–101). Early fraud warnings still require no response, but December omits November’s approximate 40% unrefunded Visa and Mastercard escalation estimate and 35%-above-fee refund guidance, and describes liability-shift evidence as possible rather than automatic (November lines 32–46, December lines 32–40). December defines `warning_closed` by closure without escalation and omits November’s 120-day closure rule (November lines 74–80, December lines 58–64). Shortened disputed-amount examples retain the same scenarios and establish no new requirements (November lines 175–184, December lines 125–134).

Approved in the independent source review.

## S2983 · Set up and configure Smart Disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-smart-disputes-setup.md` → `raw/stripe-disputes-set-up-smart-disputes-2026-12-29.md`.

**For Set up and configure Smart Disputes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

After Stripe notifies you, check the dispute in the Dashboard. You can use Smart Disputes without changing your integration. Review and send an available response yourself, or enable auto-respond so Stripe sends it at the deadline if you haven’t submitted manually. For Needs evidence, add identified evidence until you meet the threshold. High impact is advisory. For Not available, contest manually before the deadline because extra evidence cannot change eligibility (2026-12-29 lines 9–19, 70–72). If you manage disputes through the API, update your integration. The linked `2025-10-29.preview` guidance recommends `prefer_smart_disputes` to combine evidence, with fallback to supplied manual evidence while the response isn’t available. The example’s evidence alternatives trigger re-evaluation and only yield `available` if scoped rules are satisfied (lines 39–46, 78–90, 101–114).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Stripe described automatic submission before the deadline after enrollment when enough data was available (lines 9–11, 17–27). On 2026-12-29, Stripe explicitly tells you to enable auto-respond and says it sends an available response at the deadline if you haven’t submitted manually. It also explains that Needs evidence requires meeting a threshold and High impact is advisory (lines 9–19, 70–72). Both captures retain the `2025-10-29.preview` submission preferences and manual fallback when `prefer_smart_disputes` cannot use an available response (2026-11-07 lines 35–42, 107–119, 2026-12-29 lines 41–46, 78–90). The example changes `customer_email` to `customer_email_address`, with no documented migration requirement. Both retain the alternative of supplying `shipping_carrier` and `shipping_tracking_number` together, conditional eligibility after re-evaluation and the same curl request with `submit=true` (2026-11-07 lines 133–160, 2026-12-29 lines 104–131).

Approved in the independent source review.

## S2984 · Smart Disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-smart-disputes.md` → `raw/stripe-disputes-smart-disputes-2026-12-29.md`.

**For Smart Disputes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe determines eligibility for card disputes using factors including reason code, payment method, evidence availability, relevance and cost. It notifies you by email and in the Dashboard and uses AI to prepare a response. Stripe sends an available response at the deadline only if you’ve enabled auto-respond and haven’t already responded or accepted. If auto-respond is off or no response is available, send evidence by the deadline to challenge the dispute (2026-12-29 lines 7–21). You’re responsible for packet accuracy and completeness. The issuer decides the outcome, so a win isn’t guaranteed. Stripe charges the Smart Disputes fee only if you win (lines 26–28).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the guide said Stripe would submit just before timeout if you took no action and that you could disable auto-submit (line 27). On 2026-12-29, it explicitly conditions submission at the deadline on auto-respond being on, a response being available and no prior response or acceptance. It explains how to add evidence and send the prepared response yourself, and when to submit evidence manually to challenge the dispute (lines 15–21). Both captures retain the same eligibility factors, manual challenge and acceptance options, issuer decision and win-only Smart Disputes fee (2026-11-07 lines 13, 27 and 32 and 2026-12-29 lines 9, 15–21 and 28). The revised testing instructions and table labels retain all three test values and establish no new production requirement (2026-11-07 lines 38–46 and 2026-12-29 lines 34–42).

Approved in the independent source review.

## S3025 · Stripe Financial Connections

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections.md` → `raw/stripe-financial-connections-2026-12-29.md`.

**For Stripe Financial Connections, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Users authorize sharing their financial account data with a business. The December 29, 2026 overview lists businesses in 36 countries for use with US and Canadian bank accounts and describes instant bank account verification for ACH or Canadian PAD payments. Businesses can collect an account and use permissioned data such as balances. Verification alone does not establish payment success (lines 7–9, 13–52 and 54–58).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 overview named US bank accounts and ACH verification and collection (lines 9, 15 and 56). The December 29, 2026 overview adds Canadian bank accounts and explicitly describes instant verification and account collection for Canadian PAD payments, including use of balances (lines 9, 15 and 56–58). Both retain user permission and the same 36 business country codes, excluding Canada (lines 7–9 and 17–52 in both captures). These edits expand the documented scope beyond an example change and establish no launch date or new setup requirement.

Approved in the independent source review.

## S3033 · Financial Connections fundamentals

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections-fundamentals.md` → `raw/stripe-financial-connections-fundamentals-2026-12-29.md`.

**For Financial Connections fundamentals, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 Session example, the server creates a Session and sends its `client_secret` to the client, which launches `collectFinancialConnectionsAccounts`. The user consents, authenticates and selects accounts. Successful linking creates one Financial Connections Account per authorized account, but the integration must handle completed Sessions with no linked accounts if, for example, the user exits early or the bank is temporarily unavailable. For payment integrations including Setup Intents, set `verification_method` to `automatic` to allow manual entry and microdeposit verification. The server can refresh authenticated accounts and retrieve data after refresh completion (lines 13–28, 61, 72–94 and 126).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, payment integrations such as Setup Intents could configure microdeposit fallback through `verification_method` (line 92). On 2026-12-29, the guide explicitly directs payment integrations to use `automatic` for manual entry and microdeposit verification and tells Session integrations to handle completion without linked accounts, citing early exit and temporary bank unavailability (lines 92–94). Both captures retain the same successful Session example and server-side refresh sequence (lines 13–61). The expanded customer description mentions some v2 Account objects, but the returning-user instruction still calls for a Customer with an email address and the creation example is unchanged (2026-11-07, lines 99–105 and 2026-12-29, lines 101–107).

Approved in the independent source review.

## S3034 · Manage inactive Financial Connections accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections-inactive-accounts.md` → `raw/stripe-financial-connections-inactive-accounts-2026-12-29.md`.

**For Manage inactive Financial Connections accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Your integration can retrieve the Financial Connections Account or inspect the account object in the guide’s `financial_connections.account.deactivated` webhook example. For an inactive account, prompt the customer to authenticate again when `status_details.inactive.action` is `relink_required`. An action of `none` means no repair is currently possible, and a closed account requires the customer to reopen it first (2026-12-29, lines 27–36, 71–85, 90–112). For active accounts, the Dashboard filter uses an estimated deactivation date. An empty `status_details.active` means no forecast. Stripe describes 30 days’ advance notice via `financial_connections.account.upcoming_deactivation`, when you can suggest relinking or connecting another account. Integrations prompting across the same institution can use the Authorization metadata and `financial_connections.authorization.upcoming_deactivation` instead (lines 118–128).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Stripe described the estimated account deactivation date, relink conditions and 30-day notification without explaining Dashboard filtering (lines 116–124). On 2026-12-29, it retained those instructions and added that **Deactivation date** filters by `status_details.active.expected_deactivation_date`, distinct from a tokenized account number’s `expected_expiry_date` (lines 118–128). Both captures direct you to prompt the customer when the inactive action is `relink_required` (lines 29–36 in both). The Python and curl examples changed from `2026-10-28.preview` to `2026-12-16.preview` and the Python example added `pass` statements. Neither capture establishes a new required API version. Both suggest checking the event destination’s public preview API version if `status_details` is missing (November lines 48, 74–83, 91–93 and December lines 48, 74–85, 93–95).

Approved in the independent source review.

## S3037 · Verify bank account ownership with Financial Connections

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections-ownership-match.md` → `raw/stripe-financial-connections-ownership-match-2026-12-29.md`.

**For Verify bank account ownership with Financial Connections, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Your server requests an ownership match for the user’s collected Financial Connections Account. Live ownership access requires completed registration, while test data is separately available. Request `ownership` permission and set the API version and `financial_connections_ownership_match_api_preview=v1` on each match request. Prefetch is recommended, and Stripe sends a webhook when ownership data becomes available (2026-12-29, lines 9–29). Compare against an explicit Customer, the associated account holder Customer with `type` omitted, or direct `owner_information`. Supply one to four of name, email, phone and address. International numbers require `+` and country code, and only address line 2 is optional (lines 33–46, 92–105, 221–232 and 252–268). Stripe returns matched owner information, an ownership ID and per-field scores from 0 to 100 where data permits. The sample shows a null phone score with `missing_data` true. Your integration decides whether to proceed or seek more verification (lines 273–293 and 336–381).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 risk example counted email twice and omitted phone. The 2026-12-29 example averages name, address, email and phone once each. Both use illustrative thresholds of at least 70 to proceed, 60 to below 70 to request more verification, and below 60 to cancel. Your integration chooses its risk rules (both captures, lines 273–293). The request examples moved from `2026-10-28.preview` on 2026-11-07 to `2026-12-16.preview` on 2026-12-29 and renamed the Account ID placeholder. Both retain `financial_connections_account`, completed registration for live ownership access, `ownership` permission and the per-request API version and `financial_connections_ownership_match_api_preview=v1` flag. The examples establish no new mandatory version (both captures, lines 13–23, 97–100, 226–227 and 257–259).

Approved in the independent source review.

## S3039 · Relink a Financial Connections account with your user's permission

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections-relink.md` → `raw/stripe-financial-connections-relink-2026-12-29.md`.

**For Relink a Financial Connections account with your user's permission, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You prompt the customer to reauthorize a previously linked Financial Connections account. An expired or revoked TAN cannot initiate payments or payouts. For an expired TAN, Stripe requests a replacement from the institution, and successful relinking of the same account restores use of the associated payment method (2026-12-29 lines 9–15). Dashboard hosted relink (public preview) and API hosted relink (private preview) require that same account to be associated with a `Customer` or `Account` object and be `inactive`, have a TAN expiring within 30 days or face expected deactivation within 30 days. Dashboard requests and Stripe-sent hosted API emails are limited to one per account every 48 hours, resetting after completion. Direct hosted API URL delivery and embedded API relink have no frequency limit. Embedded API relink (public preview) lets you decide whether to require a specific account. Only the API routes support permission changes (lines 19–28).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, line 13 documented a replacement TAN request when an account with an expired TAN was relinked. On 2026-12-29, line 13 explicitly names Stripe as the requester and confirms that the associated payment method becomes usable again if the customer successfully relinks the same account. Both dates prohibit initiating payments or payouts with an expired or revoked TAN. Hosted relink already required the same account, while embedded API relink allowed you to choose whether to require it. The eligibility and frequency rows were reformatted without changing their rules (2026-11-07 lines 24–32, 2026-12-29 lines 24–28). The added outcome clarifies the guide without establishing a new requirement or rollout.

Approved in the independent source review.

## S3042 · Relink Financial Connections accounts used for payments or payouts.

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections-relink-api-payments-or-payouts.md` → `raw/stripe-financial-connections-relink-api-payments-or-payouts-2026-12-29.md`.

**For Relink Financial Connections accounts used for payments or payouts., who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The integration creates a Financial Connections Session for one eligible payment or payout account. The customer authenticates and selects an account through Stripe.js `collectFinancialConnectionsAccounts`. For an exact match, specify both `relink_options.authorization` and `relink_options.account`, match the holder or use `null` in holderless two-step confirmation or deferred Intent flows, and request `payment_method` plus needed data with consent. Expose the Session `client_secret` only to the intended end user, enable TLS on every page containing it and keep it out of storage, logs and URLs. Check `relink_result.account` because successful bank authentication alone does not establish a match (2026-12-29 lines 26–36, 73–103, 129–131). Relinking the same account restores initiation after tokenized account numbers expire or the institution revokes them. To accept another eligible account at the same institution, omit the account ID, retain the authorization and set `filters.require_payment_method_support=all` and `limits.accounts=1`. A newly linked account needs new payment methods. Existing ones remain unchanged (lines 16–18, 109–115). Enable US bank accounts before creating a SetupIntent. For both payments and payouts, set `customer` to the Financial Connections account’s `account_holder.customer` when present and omit `customer` when the account has no holder. For payments, show the ACH mandate and confirm the SetupIntent on the client. The payout example confirms an outbound SetupIntent. Create a bank account token from its PaymentMethod and include the same `customer` if supplied on the SetupIntent (lines 161–177, 218–239).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both the 2026-11-07 guide (lines 11–14, 22, 105–111) and the 2026-12-29 guide (lines 11–14, 26, 109–115) allow one exact account or one payment-eligible account at the same institution for payments or payouts. Existing account resources refresh automatically, while a new account leaves existing payment methods unchanged. December lines 16–18 newly explain that expired or revoked tokenized account numbers block payment or payout initiation and that relinking the same account restores it. The JavaScript example corrects `isNew` from testing membership on November line 142 to testing absence on December line 146. The optional authorization retrieval example moves from `2026-10-28.preview` on November line 252 to `2026-12-16.preview` on December line 256. These example edits establish no new version requirement for relink Sessions.

Approved in the independent source review.

## S3043 · Hosted relink

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-connections.md` → `wiki/sources/source-stripe-financial-connections-relink-hosted.md` → `raw/stripe-financial-connections-relink-hosted-2026-12-29.md`.

**For Hosted relink, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 Dashboard public preview, select eligible Financial Connections accounts, choose **Request relink** and confirm. Stripe emails the customer associated with each selected account a secure link to repair the data connection or tokenized account number (TAN). Check the account details page for relink status. Sending the email does not establish successful repair (lines 13–17, 37–42). Each account must be `inactive`, have an `expected_deactivation_date` within the next 30 days or have a TAN expected to expire within the next 30 days. An account that received a Stripe-hosted relink request in the past 48 hours is ineligible for another request unless the previous request is complete. Provide an email address for the associated Customer, customer-configured Account or, for Connect platforms, connected Account (lines 21–25). In a sandbox, the customer email must match a confirmed user email on your Stripe account. API session creation requires private preview access (lines 13, 48–50).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the guide gave Dashboard hosted relink no preview designation and described API session creation as a preview available by request (lines 11–13, 48). On 2026-12-29 it explicitly identifies the Dashboard feature as public preview and API session creation as private preview, retaining the email access request (lines 13, 50). The separate Accounts v2 guidance expands its general availability wording from Connect to Connect and Global Payouts, retaining public preview for other users and the preview version requirement for participants (2026-11-07 lines 27–29, 2026-12-29 lines 29–31). The added `expected_deactivation_date` link changes no eligibility requirement. Both captures retain the inactive status or 30-day deactivation or TAN expiry criteria, the bar on another Stripe-hosted request within 48 hours unless the previous request is complete, and the account association and email requirements. Both describe Stripe emailing the customer associated with each selected account after Dashboard confirmation. The test institutions and sandbox email restriction are unchanged (2026-11-07 lines 21–23, 35–46, 2026-12-29 lines 23–25, 37–48).

Approved in the independent source review.

## S3056 · Account checklist

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-account-setup.md` → `wiki/sources/source-stripe-get-started-account-checklist.md` → `raw/stripe-get-started-account-checklist-2026-12-29.md`.

**For Account checklist, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Before going live, enable 2FA on your Stripe account and complete the applicable checks. If you only build Stripe Apps and don’t accept payments, you can skip descriptors, successful-payment and dispute notifications, fraud and dispute management, and bank details for payment payouts. Keep account health notifications enabled, set up team access if collaborating and review App Marketplace requirements and restrictions before publishing. Checkbox progress is stored in your browser cache (2026-12-29, lines 7–24). For card charges, check public details and a 5–22-character descriptor containing at least one letter and no angle brackets or single or double quotes. Verify bank details before live charges and confirm the default currency if using multiple currencies and multiple bank accounts. Daily payouts as funds become available are the recommended default in most countries, but unavailable in Japan. Restricted businesses might need more documents and prohibited businesses cannot use Stripe (lines 26–29, 45–48, 57–60).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Stripe applied every item to all accounts, specified at least five letters in the descriptor and described daily payouts as the recommended default without a country qualification (lines 13, 19, 40). On 2026-12-29, Stripe directs readers to applicable checks and lets accounts used only to build Stripe Apps without accepting payments skip payment-specific items while retaining 2FA, account health notifications and team access when collaborating. It adds Dashboard steps for enabling 2FA, specifies at least one descriptor letter and qualifies the daily default as applying in most countries. Japan is an example of a restriction, with no rollout date given (lines 13–24, 27, 48). Both captures retain the 5–22-character range, exclude angle brackets and single or double quotes, require checking bank details before live charges and describe daily payouts as occurring when funds become available (2026-11-07, lines 19, 38–40 and 2026-12-29, lines 27, 46–48).

Approved in the independent source review.

## S3072 · Set up your account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-account-setup.md` → `wiki/sources/source-stripe-get-started-account-set-up.md` → `raw/stripe-get-started-account-set-up-2026-12-29.md`.

**For Set up your account, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Create a Stripe account, complete the safety checklist and provide Stripe with business, product and relationship details. You can test in a sandbox after account creation. Live use requires business verification and activation for the chosen service. After live service activation, changing the primary business country requires a new account (2026-12-29, lines 11–23). If you only build and test Stripe Apps without taking payments, you can skip payment processing setup. Verification still requires business information, and Marketplace publication requires account activation with a verified email address and business details plus compliance with Marketplace requirements and restrictions (lines 15–17, 29–31). You can complete business verification in the Dashboard. The optional Stripe CLI tools plugin provides account and person operations to request capabilities, check what information Stripe still needs and supply it. These operations require `--live` and credentials stored by `stripe login`. They exclude sandbox and test credentials. If an AI agent drafts commands, have it use placeholders, then enter personal data and run the commands yourself (lines 40–57).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Stripe directed users to verify in the Dashboard and described customer-visible details without qualifying payment acceptance (lines 11–15, 23–32). On 2026-12-29, Stripe explicitly exempts Apps-only building and testing without payments from payment processing setup, specifies activation and Marketplace conditions for publication, and clarifies that verification needs business information even without payments. Customer-facing disclosure applies when accepting payments (lines 15–17, 27–38). The Dashboard remains available. December also documents optional CLI verification operations requiring `--live` and `stripe login` credentials. `retrieve_direct_account --help` is an example of inspecting operation parameters, not a required verification step (lines 40–57). Both dates retain sandbox testing after account creation, business verification and service-specific activation for live use, and the requirement to create a new account to change the primary business country after live service activation (2026-11-07, lines 15–19, 2026-12-29, lines 19–23).

Approved in the independent source review.

## S3074 · Single sign-on with Entra ID

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-sso-entra-id.md` → `raw/stripe-get-started-account-sso-entra-id-2026-12-29.md`.

**For Single sign-on with Entra ID, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Configure SSO for each business email domain, retain its verification `TXT` record and test the Entra connection before choosing enforcement (2026-12-29 lines 20–28, 159–177). You can manage roles in Stripe even with **Required** SSO, or assign them through Entra, where changes take effect after the team member signs in again with the updated SAML assertion. Switching to Dashboard management preserves assignments, but switching back under **Required** SSO can lock out even administrators whose SAML role attributes are missing or incorrect because password fallback is disabled (lines 13–16, 110–124). To let Entra sign team members out of Stripe, request private preview access to single logout (lines 179–185).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the introduction said **Required** SSO meant you had to update roles through the IdP, although the guide already described Dashboard assignment and the lockout risk when switching back (lines 13, 106–120). On 2026-12-29, Stripe explicitly permits Dashboard assignment even under **Required** SSO. Both captures retain the next-sign-in condition for IdP role changes and the warning about missing or incorrect SAML attributes when reverting under **Required** enforcement (2026-11-07 lines 13, 120 and 2026-12-29 lines 15–16, 124). December adds instructions to request private preview access for Entra to sign team members out of Stripe (2026-11-07 lines 88–90, 160–163, 171–174 and 2026-12-29 lines 91–93, 164–168, 179–193). The direct SSO URL example changes `{{STRIPE_ACCOUNT_ID}}` to `{{ACCOUNT_ID}}`, while the account token still selects the account (2026-11-07 lines 190–194 and 2026-12-29 lines 211–215).

Approved in the independent source review.

## S3075 · Single sign-on with Google Workspace

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-sso-google-workspace.md` → `raw/stripe-get-started-account-sso-google-workspace-2026-12-29.md`.

**For Single sign-on with Google Workspace, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

When configuring Google Workspace SSO, verify each business email domain, retain its DNS `TXT` record, configure the SAML app and Stripe connection, and pass the integration test before saving and selecting enforcement (2026-12-29 lines 18–34, 40–71, 186–219). You can manage roles in the Stripe Dashboard even under **Required**, and existing assignments carry over when you switch to Dashboard management. If Google manages roles, Stripe applies changes when the team member signs in again with the updated assertion. Switching back to Google under **Required** can lock out members, including administrators, whose SAML role attributes are missing or incorrect because password sign-in is disabled (lines 11–14, 170–184, 221–229).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the introduction said required SSO mandated identity-provider role updates, although the guide already offered Dashboard role management and warned about switching back under **Required** (lines 11, 167–181). On 2026-12-29, Stripe explicitly says you can manage roles in the Dashboard under **Required**. Google-managed changes still take effect when the member signs in again with an updated assertion, and the switch-back lockout warning remains (lines 11–14, 170–184). The direct SSO URL example changed `STRIPE_ACCOUNT_ID` to `ACCOUNT_ID` only. Both captures say changing the final token selects a different account (2026-11-07 lines 244–247, 2026-12-29 lines 247–250).

Approved in the independent source review.

## S3077 · Single sign-on with Okta

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-sso-okta.md` → `raw/stripe-get-started-account-sso-okta-2026-12-29.md`.

**For Single sign-on with Okta, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The person configuring Okta SSO verifies each business email domain, keeps the DNS `TXT` record, connects Okta to Stripe and passes the sign-in test before saving enforcement. You can manage roles in the Stripe Dashboard even with **Required** SSO, and existing assignments carry over when you switch to Dashboard management. With Okta-managed roles, Stripe applies changes when the team member signs in again with the updated SAML assertion. Switching back to Okta under **Required** SSO can lock out users, including administrators, if their role attributes are missing or incorrect because password fallback is blocked (December 29, 2026, lines 11–14, 16–26, 176–190 and 205–229).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Okta guide said **Required** SSO meant you had to update roles through the IdP, yet it also described Dashboard role management and switching back under **Required** SSO (lines 11, 173–187). On December 29, 2026, it explicitly says you can manage roles in the Dashboard even under **Required** SSO (lines 11–14). Both captures retain the next-sign-in condition for IdP role changes, carryover when switching to Dashboard management and the lockout warning when switching back (November 7, lines 11, 175–187, December 29, lines 13, 178–190). Only the account placeholder changed in the direct login URL example, from `{{STRIPE_ACCOUNT_ID}}` to `{{ACCOUNT_ID}}`. The account token still selects the account for authentication (November 7, lines 244–252, December 29, lines 247–255).

Approved in the independent source review.

## S3078 · Single sign-on with OneLogin

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-sso-onelogin.md` → `raw/stripe-get-started-account-sso-onelogin-2026-12-29.md`.

**For Single sign-on with OneLogin, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The person configuring Stripe Dashboard SSO verifies every business email domain, keeps the DNS `TXT` records, configures OneLogin’s signed-response SAML Test Connector and tests the integration before saving. Required SSO permits only SSO sign-in, but you can still manage roles in Stripe. Switching to Dashboard management preserves assignments. With OneLogin-managed roles, changes take effect after the team member signs in again with the updated SAML assertion. Switching back to OneLogin under Required SSO can lock out users, including administrators, if SAML role attributes are missing or incorrect (December 29, 2026 lines 9–14, 24–53, 113–127 and 152–166).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the OneLogin introduction said Required SSO meant roles had to be managed through the IdP, yet the setup already offered Dashboard management and warned about switching back under Required SSO (lines 11, 54 and 110–124). On December 29, 2026, the introduction explicitly allows Dashboard-managed roles even with Required SSO. Both captures preserve existing roles when switching to Stripe and warn that missing or incorrect SAML role attributes can lock out even administrators when switching back under Required SSO (December 29 lines 11–14, 57 and 113–127). Only the direct URL example’s account placeholder changed from `STRIPE_ACCOUNT_ID` to `ACCOUNT_ID`. The final account token still selects the account (November 7 lines 181–189, December 29 lines 184–192).

Approved in the independent source review.

## S3079 · Single sign-on with a SAML identity provider

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-sso-other.md` → `raw/stripe-get-started-account-sso-other-2026-12-29.md`.

**For Single sign-on with a SAML identity provider, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You configure SAML 2.0 SSO for each business email domain, retain the verification `TXT` record and pass the sign-in test before saving. **Required** permits only SSO, but you can still manage roles in the Dashboard and retain existing assignments when switching to it. For IdP-managed roles, the IdP must send role attributes per account and changes take effect when the member signs in again with the updated assertion. Switching back to the IdP under **Required** can lock out even administrators with missing or incorrect role attributes. Active revocation uses `none` for the target account and excludes its owner. Under **Required**, you can passively revoke access by preventing IdP authentication (2026-12-29, lines 11–14, 24–34, 40–56, 83–89, 137–151, 165–179, 209–228).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the introduction required IdP role updates when SSO was required, even though the Dashboard instructions already offered direct role management. On 2026-12-29, Stripe explicitly clarified that Dashboard role assignment works under **Required**. Both captures retain existing roles when switching to Dashboard management, warn of lockout when switching back under **Required** with faulty or missing claims, and apply IdP role changes after the member signs in again with the updated assertion (November lines 11, 134–148, December lines 11–14, 137–151). The direct SSO URL example changed `STRIPE_ACCOUNT_ID` to `ACCOUNT_ID` only. Both instructions use the domain and account token to target sign-in (November lines 194–204, December lines 197–207).

Approved in the independent source review.

## S3083 · Start a team

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-teams.md` → `raw/stripe-get-started-account-teams-2026-12-29.md`.

**For Start a team, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 guide, you invite users from Dashboard **Team > Add member**, assign the lowest permissions needed for each account, review the configuration and click **Send invites**. Users added together can receive the same access, and each user can hold multiple roles in one account. Stripe emails acceptance instructions, invitations expire after 10 days, and you can edit a member’s roles after they accept (lines 11–21).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the guide directed readers to Dashboard Security history to review the past 180 days of team account activity (line 9). On 2026-12-29, it kept that instruction and added the `Activity Logs API` for programmatic retrieval of security events (line 9). This documents another retrieval method without establishing a launch date or an API lookback period. The invitation process, 10-day expiry, role editing after acceptance and notification examples stayed the same (both captures, lines 11–53).

Approved in the independent source review.

## S3084 · Custom roles

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-teams-custom-roles.md` → `raw/stripe-get-started-account-teams-custom-roles-2026-12-29.md`.

**For Custom roles, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

On December 29, 2026, Stripe’s guide says an Administrator, IAM Administrator, or Super Administrator in an enrolled account or organization can create and manage custom roles. Submitting an email requests preview access (lines 13–17, 56). Start from scratch or a template, choose only supported jobs and permissions, and assign the saved role like a built-in role. A template does not restrict those choices or automatically propagate later changes (lines 9, 37–39, 64, 70–91). Each account and organization can have up to 50 custom roles separately. Account roles can be assigned only in their originating account, while organization roles can also be assigned in member accounts. View and edit roles only where created. Sandbox testing before live use is unavailable (lines 58–68).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the private preview required an Administrator on an enrolled account. Custom roles could only narrow Support Specialist access, with 50 roles per account and assignment limited to where the role was created (lines 37–39, 54–64). On December 29, 2026, enrolled accounts and organizations can use an Administrator, IAM Administrator, or Super Administrator to create and manage roles from scratch or a template using supported jobs and permissions. Each organization has its own 50-role allowance alongside the unchanged 50 per account, and organization roles can also be assigned in member accounts (lines 37–39, 56–68, 70–91). Both guides retain write-to-read reduction, independence from later base or template changes, local viewing and editing, and no sandbox testing before live use. Only November mentions change notifications (November lines 37–39, 63–64 and December lines 37–39, 67–68). The lookup example changed from View payment data and Manage customers to View payments and View customers, and the connected-account example changed from Update connected accounts to Manage connected accounts. These examples do not establish a product rollout (both dates, lines 47–48).

Approved in the independent source review.

## S3085 · User roles

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-team-access.md` → `wiki/sources/source-stripe-get-started-account-teams-roles.md` → `raw/stripe-get-started-account-teams-roles-2026-12-29.md`.

**For User roles, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

When you assign multiple Stripe account roles, the team member receives every role’s permissions. Review the combination for unintended authority. A compromised user with invitation privileges can invite other users under an attacker’s control (December 29, 2026, lines 5–9 and 142). For Connect, a Transfer Analyst can transfer balances to connected accounts, reverse transfers and send payouts to bank accounts or debit cards already attached to the platform account. Non-Administrators need the account to require two-step authentication to transfer funds. This role cannot edit payout schedules or add or edit bank accounts (lines 148–150 and 193–224). For accounts using Identity, Identity View Only includes sensitive verification data but excludes connected-account verifications. General View Only permits non-sensitive verification data and excludes sensitive data (lines 407–409, 429–447 and 798–826). Terminal Operator can select an account and location and accept and view payments taken through the Terminal mobile app, with no refund or Dashboard access from that role (lines 846–863).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Connect Transfer Analyst role excluded external-bank payouts. On December 29, 2026, the guide permits payouts to bank accounts or debit cards already attached to the platform account. Both captures require account-enforced two-step authentication for non-Administrators with this role to transfer funds and exclude bank-detail and payout-schedule changes (both dates, lines 148–150 and 193–224). November described Identity View Only as viewing verifications and gave no data sensitivity breakdown for general View Only. December explicitly includes sensitive and non-sensitive data for Identity View Only and only non-sensitive data for general View Only. Identity View Only still excludes connected-account verifications (November lines 407–446 and 795–839, December lines 407–447 and 796–842). December adds Terminal Operator for accepting and viewing Terminal mobile app payments without refunds or Dashboard access. Terminal Specialist remains a fleet management role without payment access (November lines 721–743 and 839–841, December lines 722–744 and 842–865). These documentation additions do not establish rollout dates. Removing a repeated word from Dispute Analyst changes no permission (November lines 490–494, December lines 491–495).

Approved in the independent source review.

## S3096 · Upload supplementary  data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-data-migration.md` → `wiki/sources/source-stripe-get-started-data-migrations-supplementary-data.md` → `raw/stripe-get-started-data-migrations-supplementary-data-2026-12-29.md`.

**For Upload supplementary  data, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The person supplying supplementary migration data must first encrypt PCI data with Stripe’s PGP key, sign in to Stripe and submit the secure intake form to obtain SFTP credentials from Stripe’s Data Migration team. The uploader transfers the encrypted file through SFTP. The sample card CSV and affirmative response to GnuPG’s key-ownership warning are examples. Even if the file disappears from the folder, a successful status file in `upload-success` confirms the upload only. The guide does not establish migration completion (December 29, 2026, lines 7–11, 36–55 and 60–72).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the instruction used `gpg --import "Stripe Import Key"` while the saved file and transcript used `Stripe_Import_Key.txt` (lines 19–30). On December 29, 2026, the instruction uses `gpg --import Stripe_Import_Key.txt`, matching both (lines 19–30). This corrects the command’s input filename. Both captures retain the same PCI encryption requirement, signed-in migration intake for SFTP credentials and `upload-success` check for a successful transfer (lines 11, 60 and 66–72 in each capture).

Approved in the independent source review.

## S3114 · Send payouts by paper check

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-global-payouts.md` → `wiki/sources/source-stripe-global-payouts-send-money-paper-checks.md` → `raw/stripe-global-payouts-send-money-paper-checks-2026-12-29.md`.

**For Send payouts by paper check, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs the sender to use a financial account to send a USD paper check through the `Payout Intents API` or `Outbound Payments API`. Request private preview access from Stripe and use a restricted key with the required permissions for live requests. Creating a `PayoutIntent` requires `Money Management Payout Intents: Write` (lines 7–17). Before saving a destination, request paper check capabilities on the money manager account that owns the sending financial account and on the recipient account. Submit each account’s requirements, including recipient identity information separate from the check details. Save a `check_send` destination with `usage_intent=payment`, a US mailing address and a payee name of at most 35 characters. Setup uses the recipient ID in `Stripe-Context`, prefixed with the connected account ID and `/` when applicable. A `succeeded` setup yields a reusable payout method (lines 19–61). Retrieve both accounts and wait for both capabilities to be `active`. For either payment API, use the connected account ID alone in `Stripe-Context` or omit it for a platform payment. Provide a signature of at most 30 characters. The optional memo allows up to 100 characters and shipping defaults to `standard` (lines 65–78, 111–140). Confirm a `PayoutIntent` when required and monitor failures. After Stripe mails the check, retrieve the attempt’s `OutboundPayment` for delivery status. Setup success alone establishes neither mailing nor delivery (lines 109, 222–234). In a sandbox, only `check_send_success`, `check_send_expired` and `check_send_undeliverable` simulate the listed outcomes. Other signatures produce an error (lines 236–244).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide described saving a check destination and creating an `OutboundPayment`. It required the connected owner’s `Stripe-Account` for attachment uploads and left platform uploads unexplained (lines 7–17, 47–53, 85–97). On December 29, 2026, it also documents `PayoutIntent`, its `Money Management Payout Intents: Write` permission and confirmation when required. It identifies private preview access, directs senders to request both accounts’ capabilities before setup, specifies `usage_intent=payment` and requires both capabilities to be `active` before sending (lines 7–34, 61–70, 76–109). Payment `Stripe-Context` and upload `Stripe-Account` use the connected account ID for connected payments and are omitted for platform payments, even though the upload example shows the connected case. December also specifies a 100-character optional memo, `standard` shipping by default, post-mailing tracking and sandbox-only test signatures (lines 72–74, 144–156, 222–244). Both dates retain the live restricted-key requirement, USD payouts from a financial account, reusable US check destinations, recipient-scoped setup, a 35-character payee limit, a 30-character sender signature limit and PDF-only attachments of up to 5 standard or 50 priority pages with `purpose=check_send_attachment` (November lines 9–23, 47–53, 85–97, December lines 9–13, 34–36, 61–72, 144–156). The v2 sample versions changed from `2026-10-28.preview` to `2026-12-16.preview` (November lines 28, 58, 102, December lines 41, 83, 116, 163, 195). Those example edits establish no mandatory migration or launch date.

Approved in the independent source review.

## S3116 · Supplemental pricing information

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-global-payouts.md` → `wiki/sources/source-stripe-global-payouts-supplemental-pricing-information.md` → `raw/stripe-global-payouts-supplemental-pricing-information-2026-12-29.md`.

**For Supplemental pricing information, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe’s December 29, 2026 guide lists 0.50 CAD for a cross-border Global Payouts transfer to Canada by EFT. Stripe deducts the fixed fee from the sender’s funding balance, converting the fee at the mid-market rate if the currencies differ. Domestic allowances depend on the sender’s country (lines 17–40). For payout currency conversion, Stripe charges the higher of the two FX rates in either direction. Its flat-rate platform fee applies only to monthly volume above 1 million USD. Negotiated pricing groups do not affect standard self-serve pricing (lines 49–66).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s Global Payouts local-rail table had no separate Canada row (lines 25–40). On December 29, 2026, it lists Canada EFT at 0.50 CAD (lines 25–41). This is a newly documented fee, with no launch date established. The platform fee wording changed from “flat” to “flat-rate” but still applies only to monthly volume above 1 million USD (November 7, line 59 and December 29, line 60). The higher-rate FX rule and USD/BRL example were unchanged (November 7, line 50 and December 29, line 51).

Approved in the independent source review.

## S3121 · Stripe health alerts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dashboard.md` → `wiki/sources/source-stripe-health-alerts.md` → `raw/stripe-health-alerts-2026-12-29.md`.

**For Stripe health alerts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe monitors integration issues and notifies your team. The December 29, 2026 guide gives all users Basic email and Workbench alerts and places Link SMS delivery declines under Advanced alerts for Growth, Premium or Enterprise Support, which also provide webhook delivery. Connect coverage includes the platform and corresponding connected accounts (lines 9–24, 83–85 and 132–134). Account administrators can opt in or out of Basic alerts. Contact your technical account manager for Advanced email recipients. Organization administrators receiving Advanced alerts can manage all accounts’ preferences and increase sensitivity for earlier alerts at lower impact (lines 40–52). You can generate tests in Workbench Blueprints and see them in Health without email. Stripe says reliance on alerts is at your own risk and disclaims liability for accuracy and decisions based on them (lines 11 and 136–138).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Advanced list ended with private-preview Billing method errors (lines 132–138). On December 29, 2026, it also documented Link SMS code delivery declines under a separate heading without a private-preview label (lines 128–138). This documents coverage without establishing a launch date. Both guides specify Growth, Premium or Enterprise Support for Advanced alerts and say Workbench Blueprint tests appear in Health without email (both dates, lines 19–20 and 136–138). The same Terminal examples moved onto one line and the private-preview fraud alert linked to a different guide. Neither edit changed a requirement (November 7, lines 66–70 and 115, December 29, lines 66 and 111).

Approved in the independent source review.

## S3123 · Access verification results

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-identity.md` → `wiki/sources/source-stripe-identity-access-verification-results.md` → `raw/stripe-identity-access-verification-results-2026-12-29.md`.

**For Access verification results, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs the business to minimize access to users’ personal data and consider controlled Dashboard access. Its server can read `status` with a secret key without expansion. Stripe creates a `VerificationReport` once all checks for a submitted session are processed. For sensitive results, the server must use a restricted key with **Identity Verification Results** and **Recent Detailed Verification Results** set to **Read** and expand the needed fields (lines 11–31, 49–51, 85–86, 93–100). For client display, use **Files Write** and send a `FileLink` URL expiring within 30 seconds. For server processing or internal review, **Files Read** and a report file ID allow direct retrieval of image bytes without a link. Disk storage is optional. Restrict access and retention because session redaction leaves local copies intact (lines 132–138, 142–188). Technical access alone does not authorize sharing or retention. The guide warns that some countries, including Germany, have laws prohibiting sharing ID document images or keeping them longer than necessary (line 138). The guide alternates between processing and submission for the 48-hour cutoff. For longer access, save production server IP restrictions before adding **All Detailed Verification Results** (lines 35–36, 215–227).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s guide directed integrations to use **Files Write** and a short-lived `FileLink` for collected images and recommended avoiding server downloads (lines 86, 140–172). On December 29, 2026, it retains that client display route and the 30-second maximum for document and selfie links, while explicitly documenting direct downloads for server processing or internal review with **Files Read**, a report file ID and no link. The curl example saves the bytes to disk, which is optional. Session redaction does not remove local copies (lines 86, 140–188). Both captures require restricted credentials and expansion for sensitive API results and warn about country-specific restrictions on sharing and retaining ID document images, including in Germany (both dates, lines 85, 97–100, 138). The November name row specified `last_verification_report` despite the Node.js example expanding `verified_outputs`. December aligns the row with that unchanged example and changes the ID number type path from `last_verification_report.document.id_number.type` to `last_verification_report.id_number.id_number_type`, retaining `last_verification_report` expansion (both dates, lines 19, 23, 53–73). These edits establish documented guidance without establishing a rollout date.

Approved in the independent source review.

## S3129 · Supported use cases and locations for Stripe Identity

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-identity.md` → `wiki/sources/source-stripe-identity-use-cases.md` → `raw/stripe-identity-use-cases-2026-12-29.md`.

**For Supported use cases and locations for Stripe Identity, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A business assessing Stripe Identity must check its location, intended use and industry. The December 29, 2026 guide lists GB, JP and US for general availability and 31 other business locations for self-serve public beta. Coverage of identity documents from more than 120 countries does not establish business eligibility (lines 9–51). The business may not verify minors or anyone under 16, anyone located in or resident in the Russian Federation or China, or anyone with direct or indirect links to the other listed jurisdictions or high-risk parties. The guide also excludes resale or onward distribution, government or law enforcement use, covered entities’ processing of HIPAA-covered PHI and US FCRA-covered activities (lines 57–68). Using Stripe Identity as or in furtherance of a prohibited or restricted business is generally barred. Only for stand-alone Identity in the US or UK may the following restricted categories use it without pre-approval. They are financial products and services, non-fiat currency and stored value, tobacco, travel, and pharmaceuticals, medical devices and telemedicine if the data provided is outside HIPAA (lines 69–74). The guide does not confirm approval for an individual business.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, businesses were instructed to exclude anyone linked directly or indirectly to the Russian Federation or China (lines 66–69). On December 29, 2026, the guide instead excludes anyone located in or resident in either country. The direct or indirect links test remains for the other listed jurisdictions and high-risk parties (lines 66–68). Both captures distinguish document coverage from business eligibility. The wording changed from “hundreds of countries” to “more than 120 countries” (line 13 in both), which does not establish that coverage changed. The general availability and self-serve public beta lists, other use restrictions and US or UK stand-alone pre-approval exception remained unchanged (November 7 lines 15–51, 57–65, 70–75 and December 29 lines 15–51, 57–65, 69–74). Neither change was an example edit.

Approved in the independent source review.

## S3132 · The Verification Sessions API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-identity.md` → `wiki/sources/source-stripe-identity-verification-sessions.md` → `raw/stripe-identity-verification-sessions-2026-12-29.md`.

**For The Verification Sessions API, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Your integration creates a Stripe Identity `VerificationSession` for a `document` or `id_number` check and passes the server-obtained client secret only to the intended user over TLS. Keep it out of logs and URLs. After the user submits information, Stripe processes the checks and creates a `VerificationReport`. All checks passing yields `verified`. Any failed check yields `requires_input`, and a retry requires retrieving the session for a fresh URL or client secret (December 29, 2026, lines 15–18, 36–38, 78–84, 117, 139, 230–232). You can permanently cancel before `processing` or `verified`. To redact through the Dashboard or API, wait for processing to finish. Redaction can take up to 7 days and leaves the session retrievable but uneditable. Redacting in `requires_input` moves the session to `canceled` but sends only `identity.verification_session.redacted`. Track `redaction.status` or explicitly subscribe a webhook endpoint to that event because all-events subscriptions exclude it (lines 145, 154–163, 205, 233–234).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe documented up to 4 days for redaction, named `requires_action` for automatic cancellation and said cancellation or redaction sent `.canceled` (lines 161, 205, 233). On December 29, 2026, the guide gives up to 7 days and clarifies that redacting in `requires_input` moves the session to `canceled` but sends only `identity.verification_session.redacted` (lines 161, 205, 233). Both captures require waiting for `processing` to finish and explicitly subscribing a webhook endpoint to `.redacted`, which all-events subscriptions exclude (both dates, lines 205, 234). The corrected `last_error.reason` link, JSON punctuation and renamed session ID placeholders in the cancel and redact examples leave the documented handling and operations unchanged (both dates, lines 96, 117, 148, 157).

Approved in the independent source review.

## S3144 · Automatic collection

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-automatic-collection.md` → `raw/stripe-invoicing-automatic-collection-2026-12-29.md`.

**For Automatic collection, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For one-off invoices, you configure recovery settings and Stripe retries failed card payments through enabled Smart Retries when `auto_advance=true`. New accounts default to up to 8 retries within 2 weeks. You can disable Smart Retries and define custom rules. When Stripe schedules an automatic retry under either policy, the December 29, 2026 Automatic collection guide says `next_payment_attempt` on `invoice.payment_failed` shows the scheduled time, which does not confirm payment success (lines 9, 18–22). The November 7, 2026 Smart Retries guidance cited in the historical chapter directed Automations users to `invoice.updated` instead of `invoice.payment_failed` for this field (lines 55 and 79). The December guide leaves that exception unresolved. With partial-payment reconciliation enabled, Stripe credits a shortfall within your configured tolerance on a partially paid invoice and marks it `paid` even if the customer paid less than the total. USD 20 is an example (December 29, line 38). Stripe skips scheduled one-off reminders for processing payments but sends them for open payments or those requiring customer action (lines 42–44).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 Automatic collection guide linked `next_payment_attempt` on `invoice.payment_failed` to enabling dunning (line 22). The December 29, 2026 guide describes the field as showing the retry time when Stripe schedules an automatic retry through Smart Retries or a custom schedule (line 22). The separate November 7 Smart Retries guidance cited in the historical chapter directed Automations users to `invoice.updated` instead of `invoice.payment_failed` for this field (lines 55 and 79). December’s Automatic collection wording leaves the current applicability of that exception unresolved. Both Automatic collection captures retain enabled card Smart Retries for `auto_advance=true` and the new-account default of up to 8 retries within 2 weeks (lines 18–20). The finalized-invoice option changed from **Email finalized invoices to customers** to **Send finalized invoices to customers** while remaining limited to `send_invoice` (both dates, line 36). December omits logo from November’s branding list without documenting removal of the capability (both dates, line 30). USD 20 remains an example of a configurable reconciliation tolerance (both dates, line 38).

Approved in the independent source review.

## S3152 · Customize invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-customize.md` → `raw/stripe-invoicing-customize-2026-12-29.md`.

**For Customize invoices, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

As the invoice issuer, you can use a Dashboard rendering template to reorder supported PDF sections and add static or CEL-generated plain text. A shipping ID from metadata is one example. You remain responsible for invoice accuracy, tax and local compliance (December 29, 2026, lines 9–18 and 186–188). Update Public business information to change the displayed business name or support details. Stripe falls back to the business address when no support address is set and saves the business name at finalization, so later name changes affect drafts but leave finalized invoices unchanged. Finalization locks the footer and up to four custom field pairs, while PDF page size remains editable (lines 109–113, 126–138, 148–160 and 256–260).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described templates, line grouping and public support information. On December 29, 2026, it additionally links to combined proration line items and documents template-based ordering of supported PDF sections, static or CEL-generated plain text, the business address fallback and the business name saved at finalization (November lines 9–17, 181–185 and 251–253, December lines 9–18, 182–188 and 256–260). The December Accounts v2 notice adds Global Payouts to Connect under general availability. Both notices require users in public preview to specify a preview version (November lines 19–25, December lines 20–26). Both captures allow up to four custom field pairs and lock those fields at finalization. Both permit PDF page size changes to A4 or Letter even after finalization (November lines 127–137 and 149, December lines 128–138 and 150). The A4 example changes only the customer account ID placeholder, and revised links leave `custom_fields`, `rendering[pdf][page_size]` and `shipping_details` unchanged (November lines 127, 157–169 and 249, December lines 128, 158–170 and 254).

Approved in the independent source review.

## S3153 · Use the Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-dashboard.md` → `raw/stripe-invoicing-dashboard-2026-12-29.md`.

**For Use the Dashboard, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The Dashboard user selects a Billing plan, creates an invoice for an existing or new customer, adds items and chooses how to charge or send it. Exiting the editor saves a draft. A new customer needs a name, but email is optional in the editor (December 29, 2026, lines 9, 17–25 and 31–45). When the customer pays an invoice or makes a subscription payment, Stripe creates an itemized receipt. Automatic receipt email requires **Successful payments** enabled and the customer’s email. For proof of payment, send the receipt from **Invoice details**. The invoice PDF does not show paid status or the balance after a partial payment. Customers can check both status and balance on the hosted invoice page (lines 64–68).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 (lines 64–66) and December 29, 2026 (lines 64–66) both say Stripe creates itemized receipts for invoice and subscription payments, automatic email requires **Successful payments** and the customer’s email, and customers can download receipts after payment. November 7 ended that guidance before See also (line 68). December 29 adds that the invoice PDF stays unchanged after payment, the receipt proves the amount paid and payment date, and the hosted invoice page shows current status and remaining balance (line 68). This clarifies which document to use without changing the receipt email requirements.

Approved in the independent source review.

## S3154 · Issue credit notes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-dashboard-credit-notes.md` → `raw/stripe-invoicing-dashboard-credit-notes-2026-12-29.md`.

**For Issue credit notes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, you select a finalized `open` or `paid` invoice in the Stripe Dashboard, choose **More actions** → **Issue a credit note**, select a reason and submit the note. An open invoice can’t have a pending payment when you issue the note. The note preserves the invoice and records no payment, even when reducing the open balance to zero changes its status to `paid` (lines 7–15, 43–63). Combined notes can’t exceed the invoice total. For a paid invoice, choose Stripe refunds, invoice balance credits or refunds recorded outside Stripe totaling the note amount. No payment-method refund happens automatically (lines 25–27, 70–74). For line-based credits, preview the reduced total before allocating it because the grant-funded share is deducted. Restore that share with a separate billing credit grant (lines 19–21).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Dashboard steps already offered a card refund alongside balance credit and an outside refund, although the introduction omitted the card option. The warning referred to a pending `payment_intent` (lines 21–23, 55–59). On December 29, 2026, the introduction explicitly includes Stripe refunds, the warning covers a pending payment on the open invoice, and the guide adds separate grant restoration and line-credit preview guidance (lines 19–27, 59–63). Both dates cap combined notes at the invoice total and require paid-invoice allocations to equal the note total (November line 23, December line 27). In the 200 USD example with 150 USD of invoice balance applied, November described refunding up to 50 USD and carrying the excess to the next invoice (line 66). December says that after the customer pays 50 USD, you can refund up to 50 USD less prior refunds through Stripe. For a full 200 USD note with the full 50 USD refunded, credit the remaining 150 USD to invoice balance or record an outside refund. The guide expressly rules out an automatic payment-method refund (lines 70–74). These amounts illustrate the allocation choice, not a new general refund limit.

Approved in the independent source review.

## S3158 · Group invoice line items

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-group-line-items.md` → `raw/stripe-invoicing-group-line-items-2026-12-29.md`.

**For Group invoice line items, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, you configure CEL grouping policies in Stripe Dashboard Invoice Templates and apply the template in the invoice editor to new or draft invoices, including draft subscription invoices. Applying it in the subscription editor covers all future invoices from that subscription. Finalized invoices are excluded (lines 23, 29 and 88–94). Stripe groups remaining matching lines in policy order under equal result strings. Customers see expanded summaries by default or just the group subtotal when you hide the lines (lines 9–11, 52 and 84–86). The preview uses API version `2022-11-15`, allows up to 10 policies per template, 1,024 characters per expression and one expansion level, and excludes some public fields. Later versions and preview features are not automatically supported (lines 29–34).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 described a beta and showed a proration grouping example (lines 9–12, 32 and 140–152). December 29, 2026 uses the term preview and adds a link to separate instructions for displaying a subscription proration credit and debit as one line (lines 13, 34 and 106). The grouping example still reverses the positive and negative labels between prose and CEL. Table reformatting introduced no new grouping requirement. Both captures require Dashboard Invoice Templates, retain API version `2022-11-15` without automatic support for later versions or preview features, and limit templates to 10 policies and expressions to 1,024 characters and one expansion level. Both allow new or draft invoices and future invoices from a configured subscription, excluding finalized invoices (November lines 21–32 and 102–104, December lines 23–34 and 92–94).

Approved in the independent source review.

## S3159 · Hosted invoice page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-hosted-invoice-page.md` → `raw/stripe-invoicing-hosted-invoice-page-2026-12-29.md`.

**For Hosted invoice page, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The business can have Stripe email the hosted invoice link or copy and send it directly. Customers can review the invoice, download PDFs and pay with enabled methods or their default payment method even if the invoice configuration omits it (December 29, 2026, lines 9–18, 42–52 and 63–69). To change the name on a draft invoice, update Public business information before finalizing it. Stripe retains the name at finalization despite later changes and uses the business address if no support address is set (lines 147–151).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe listed brand color, logo and icon for the hosted page. On December 29, 2026, it still listed brand color and icon but omitted logo, which does not establish that rendering changed (November lines 54–62, December lines 54–61). Both captures direct readers to Public business information for invoice contact details. December newly explains that an unset support address defaults to the business address and that business name changes affect drafts but leave finalized invoices unchanged (November lines 148–150, December lines 147–151). These are documentation changes, with no example edit or new rollout date stated.

Approved in the independent source review.

## S3164 · Generate credit notes programmatically

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-integration-programmatic-credit-notes.md` → `raw/stripe-invoicing-integration-programmatic-credit-notes-2026-12-29.md`.

**For Generate credit notes programmatically, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The API user issues a credit note against a finalized `open`, `paid` or `uncollectible` invoice. The December 29, 2026 guide works through open and paid invoices only (lines 7–9, 27–43 and 66–75). A credit that reduces an open invoice’s amount due to zero automatically marks it `paid`. Only notes on open invoices can be voided, reversing the adjustment (lines 43 and 115–122). A paid invoice’s amount due stays unchanged. The user can create or link a refund, credit the customer’s invoice balance or record an external adjustment. `refund_amount`, `credit_amount` and `out_of_band_amount` must sum to `post_payment_amount` (lines 66–75 and 101–113). A credit note does not restore applied billing credit grants. Create a separate grant to restore them. For line-based credits on invoices with grants, preview `pretax_credit_amounts` and `total` before allocating a refund or invoice balance credit (lines 23–25). The cumulative credit on each negative invoice line must be negative and at least the original line amount. The note total must remain positive, and custom lines cannot carry negative amounts (lines 163–167).

PASS · Q1 covers Stripe Invoicing API credit notes for finalized open, paid or uncollectible invoices. The API user issues the note. An open invoice becomes paid when the amount due reaches zero. A paid invoice’s amount due remains unchanged, and the three allocation amounts must sum to the note’s post_payment_amount. Applied billing grants require separate restoration. The answer correctly scopes preview guidance, voiding eligibility and negative-line restrictions. December 29 evidence appears at lines 7–9, 23–25, 27–43, 66–75, 101–122 and 163–167.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described an external credit as the remainder of the invoice `amount` after subtracting refunds and balance credits. Its example already passed `out_of_band_amount` explicitly (lines 97–109). On December 29, 2026, Stripe directs the API user to record external credits with `out_of_band_amount` and requires that it, `refund_amount` and `credit_amount` sum to the credit note’s `post_payment_amount`. The example retains the same allocations of 100 for the refund, 200 for the balance credit and 200 for the external credit (lines 101–113). December also clarifies that `credit_amount` credits the invoice balance and that restoring applied billing credits requires a separate grant. It adds a line-based preview check before allocation (November lines 21–37, December lines 21–41). Both captures say an open invoice becomes `paid` when a credit brings the amount due to zero and a paid invoice’s amount due stays unchanged (November lines 39 and 64–71, December lines 43 and 68–75). Both retain the cumulative bound on each negative line, the positive note total and the prohibition on negative custom lines (November lines 159–163, December lines 163–167). Quoting the invoice argument in the curl examples changes no documented requirement (November line 102, December line 106).

PASS · Q2 compares the same programmatic credit-note workflow. November 7 lines 97–109 describe an external remainder while explicitly supplying out_of_band_amount. December 29 lines 101–113 specify recording that amount and reconciling allocations to post_payment_amount. The example amounts remain unchanged, and quoting the invoice argument changes no documented requirement. December adds grant restoration and preview guidance and distinguishes invoice balance from grants (November lines 21–37 and December lines 21–41). Invoice status outcomes and negative-line restrictions remain unchanged (November lines 39, 64–71 and 159–163 and December lines 43, 68–75 and 163–167).
