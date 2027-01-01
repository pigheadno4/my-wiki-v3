# Stripe S62 answer checks

Two questions per capture. Each answer was checked in full source review or raw coverage review. The fixed sample also received an independent answer and navigation audit.

## S0052 · Create an Account Session

`wiki/stripe-index.md` → `raw/stripe-api-account-sessions-create-2026-12-29.md`

**For “Create an Account Session”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe documents how a Connect platform creates an Account Session through POST /v1/account_sessions for a connected account. The platform must supply the account identifier as a string and a components object mapping embedded components to their configurations. A successful call returns an Account Session containing a single-use token the platform can use on its frontend to grant client-side API access (lines 7, 12–19 and 205–215). The example enables account onboarding, payments, payouts and balances. Those four selections are illustrative (lines 15–19).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Create an Account Session”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

From November 7 to December 29, 2026, the v1 curl example changed its authentication argument from `-u "<<YOUR_SECRET_KEY>>"` to `-u "<<YOUR_SECRET_KEY>>:"` and its Stripe-Version header from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–14). The response example changed `features.instant_payouts` from the string `"disabled"` to Boolean `false` under `components.balances`, `components.payouts` and `components.instant_payouts_promotion`. Balances and payouts remained enabled, and the promotion remained disabled (both captures, lines 50–58, 151–159 and 181–187). The required account and components parameters, example component selections and successful return stayed the same (both captures, lines 15–19 and 205–215). The edits matter when copying the request or matching a test fixture. They do not establish a new authentication requirement, a universal response type change or a change in payout eligibility.

Approved in the independent raw coverage review.

## S0089 · List all balance transactions

`wiki/stripe-index.md` → `wiki/concepts/stripe-balance-transactions.md` → `wiki/sources/source-stripe-api-balance-transactions-list.md` → `raw/stripe-api-balance-transactions-list-2026-12-29.md`

**For “List all balance transactions”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference tells Stripe API callers to use at most one of `payout` and `source` when listing transactions that contributed to the Stripe account balance. `payout` selects transactions paid out under a specified automatic Stripe payout ID. `source` selects transactions associated with a given object (lines 7, 63–67). The `GET /v1/balance_transactions` example uses a secret key and `2026-12-16.endive` (lines 13–17). Results appear most recent first. The `data` array contains up to `limit` transactions, with a default of 10 and an allowed range of 1–100, and is empty when no more transactions are available (lines 7, 60–61, 75–77).

Approved in the independent source review.

**What changed from November 7 to December 29 in “List all balance transactions”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described the optional `payout` filter for automatic Stripe payouts only and `source` for transactions associated with a given object. It did not say whether callers could combine them (lines 63–67). On December 29, 2026, Stripe retained both scopes and explicitly prohibited combining the filters in either parameter description (lines 63–67). Callers should omit one or both from each `GET /v1/balance_transactions` request. The curl example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 14–17). These edits do not establish that combined requests previously worked, when enforcement began or that callers must upgrade to the example version.

Approved in the independent source review.

## S0094 · Archive a billing alert

`wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-alerts-setup.md` → `raw/stripe-api-billing-alert-archive-2026-12-29.md`

**For “Archive a billing alert”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference says an API caller can archive a billing alert by sending `POST /v1/billing/alerts/{id}/archive` with its required string ID. Archival permanently removes the alert from the list view and list results. The caller can still retrieve it but cannot reactivate it. Stripe returns the alert with its updated status. The secret-key request example uses `2026-12-16.endive` and the response shows `archived`. The reference specifies no additional account eligibility conditions (lines 7, 16–18, 25–35 and 39–46).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Archive a billing alert”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said archival removed a billing alert from the list view and APIs, leaving individual retrieval unclear (line 7). On December 29, 2026, Stripe specified removal from the list view and list results and confirmed that API callers can still retrieve an archived alert but cannot reactivate it (line 7). Callers can therefore use direct retrieval to look up an archived alert. Both references describe irreversible archival, require the alert ID and return the alert with its updated status (lines 7 and 39–46 in both). The cURL example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (lines 16–18 in both). The comparison establishes clearer documentation, without establishing when service behavior changed or requiring a version upgrade.

Approved in the independent source review.

## S0109 · Credit Grants

`wiki/stripe-index.md` → `raw/stripe-api-billing-credit-grant-2026-12-29.md`

**For “Credit Grants”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference describes a credit grant as an API resource recording billing credits allocated to a customer you invoice for a metered subscription (line 41). It lists operations to create, update, retrieve, list, expire and void grants (lines 7–31) and events for grant creation and updates (lines 33–39). It does not specify which accounts have access.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Credit Grants”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 41 described allocating “some billing credits to a customer.” On December 29, 2026, line 41 described allocating “billing credits to a customer you invoice for a metered subscription.” The edit clarifies the invoicing relationship and subscription type. Both captures list the same endpoints and events (lines 7–39). The wording alone does not establish a new eligibility restriction or a change in request validation.

Approved in the independent raw coverage review.

## S0162 · The Cash balance object

`wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-customer-balance.md` → `raw/stripe-api-cash-balance-object-2026-12-29.md`

**For “The Cash balance object”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 29, 2026 Cash balance object reference tells API users how to interpret a Customer’s available cash and check the cash-balance condition before deleting that Customer. A positive balance in any currency blocks deletion. You can delete the Customer after all of its cash balances reach zero. The nullable `available` map records amounts in the smallest currency unit (lines 29–30). `customer` identifies the Customer and nullable `customer_account` identifies an Account representing a customer (lines 32–36). `livemode` is true only in live mode and false in a sandbox (lines 38–39). The reference describes the object and deletion condition without specifying caller permissions or documenting a completed deletion.

Approved in the independent source review.

**What changed from November 7 to December 29 in “The Cash balance object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said you could not delete a Customer with any cash balances, even if the balance was zero (line 30). On December 29, 2026, Stripe explicitly permits deletion after all of the Customer’s cash balances reach zero. A positive balance in any currency still blocks deletion (line 30). Check every currency before deleting the Customer. Both captures retain the nullable `available` map and smallest-currency-unit amounts (lines 29–30). November described `livemode` as false in test mode. December says it is false in every non-live environment, explicitly including sandboxes (both line 39). The example remains unchanged (both lines 9–22). These edits clarify documented eligibility and mode interpretation without establishing when runtime behavior changed or whether a particular deletion succeeded.

Approved in the independent source review.

## S0202 · Confirmation Tokens

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-api-confirmation-tokens.md` → `raw/stripe-api-confirmation-tokens-2026-12-29.md`

**For “Confirmation Tokens”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 REST overview says an unused `ConfirmationToken` expires 12 hours after creation. Your server can use the token to confirm a `PaymentIntent` or `SetupIntent` with data collected by Stripe.js. Successful confirmation writes the token’s values onto the Intent (lines 17–19). The overview lists retrieval by ID and a separate creation endpoint for test tokens (lines 7–15).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Confirmation Tokens”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the overview described the Stripe.js handoff to your server and the transfer of token values onto a `PaymentIntent` or `SetupIntent` after successful confirmation, without stating an expiration period (lines 17–22). On December 29, 2026, it retained those conditions and specified that an unused `ConfirmationToken` expires 12 hours after creation (lines 17–24). Integrations that delay server confirmation should use the token before that deadline. The captures do not establish when enforcement began or that unused tokens previously lasted indefinitely.

Approved in the independent source review.

## S0203 · The Confirmation Token object

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-api-confirmation-tokens-object.md` → `raw/stripe-api-confirmation-tokens-object-2026-12-29.md`

**For “The Confirmation Token object”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 29, 2026 REST object reference tells integrations to account for a 12-hour lifetime from creation for an unused `ConfirmationToken`. Once it expires, the integration cannot use it to confirm a `PaymentIntent` or `SetupIntent` (lines 86–90). The nullable `payment_method_preview` holds Payment Element details used to create a `PaymentMethod` at confirmation. The nullable Intent IDs record which Intent the token was used to confirm and do not establish payment success (lines 101–108 and 124–125). If `setup_future_usage` is set and the `PaymentIntent` has a Customer, the payment method attaches to that Customer after confirmation and any required user actions. Use `on_session` for customer-present reuse only or `off_session` if the customer may be absent (lines 113–122).

Approved in the independent source review.

**What changed from November 7 to December 29 in “The Confirmation Token object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said an expired `ConfirmationToken` could no longer confirm a `PaymentIntent` or `SetupIntent`. Only the example showed timestamps 12 hours apart (lines 13–14 and 89–90). On December 29, 2026, Stripe retained that example and restriction and explicitly documented that an unused token expires 12 hours after creation (lines 13–14 and 89–90). Integrations deferring confirmation must use the token before it expires. November described `livemode` as `true` in live mode and `false` in test mode (lines 92–93). December specifies `false` for every non-live object, explicitly including sandbox objects (lines 92–93). The edits do not establish when enforcement began or that runtime behavior changed.

Approved in the independent source review.

## S0211 · Coupons

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-api-coupons.md` → `raw/stripe-api-coupons-2026-12-29.md`

**For “Coupons”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Coupons API overview lists v1 operations to create, update, retrieve, list and delete coupons and identifies events for creation, deletion and updates (lines 7–38). You can apply coupons to customers’ subscriptions, invoices, Checkout Sessions, quotes and other supported billing objects. Optional `applies_to.products` independently limits which product line items qualify. Fixed discounts take a percentage or amount off. The overview describes custom script calculations for subscriptions and invoices only. Coupons do not work with conventional one-off charges or PaymentIntents. The overview specifies no account eligibility or preview requirements (line 40).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Coupons”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the overview described percentage or amount discounts and named subscriptions, invoices, Checkout Sessions and quotes as application targets (line 40). On December 29, 2026, it calls those discounts fixed, adds custom script calculations for subscriptions and invoices, and explains that you can restrict eligible product line items with optional `applies_to.products` independently of where you apply the coupon (line 40). Both dates retain the named billing objects and exclude conventional one-off charges and PaymentIntents (line 40). The v1 endpoints and events are unchanged (both dates, lines 7–38). The clarification does not establish newly available features, changed request validation or custom coupon support across every listed object.

Approved in the independent source review.

## S0212 · Create a coupon

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-subscriptions-coupons.md` → `raw/stripe-api-coupons-create-2026-12-29.md`

**For “Create a coupon”, which action or information is documented, who can use it and under what conditions?**

The 2026-12-29 reference describes creating coupons in the Stripe Dashboard or through `POST /v1/coupons`. The API caller receives a Coupon object (lines 7–9, 13–18, 97–99). Supply `percent_off` greater than 0 and at most 100, or a positive integer `amount_off` with a three-letter ISO `currency`. Only `amount_off` supports `currency_options`, with supported three-letter ISO currency keys (lines 44–54, 88–89). If the caller supplies `custom` calculation configuration, `type` must be `custom`. The reference gives no account eligibility rules or exemption from the ordinary discount inputs for this configuration (lines 9, 45, 56–57, 89, 94–95). Subscription duration defaults to the first charge. `forever` covers all charges and `repeating` requires a positive number of whole months. A positive `max_redemptions` caps use before invalidation. `redeem_by` cannot exceed five years in the future and blocks application to new customers after the deadline (lines 59–78, 91–92).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a coupon”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On 2026-11-07, Stripe’s Create a coupon REST reference omitted `custom` and `type` from the request parameters (lines 42–93). On 2026-12-29, it documents an optional `custom` calculation object and directs callers who supply it to set `type=custom` (lines 56–57, 94–95). Both dates still require `amount_off` when `percent_off` is absent, `currency` when `amount_off` is supplied and `percent_off` when `amount_off` is absent. Neither documents a custom exception (November lines 9, 44–54, 85–86 and December lines 9, 44–54, 88–89). The curl example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive`. Both examples explicitly request 25.5% off forever and show the same test-mode Coupon (both dates, lines 13–40). The subscription default remains `once` (November lines 56–64 and December lines 59–67). The changes do not establish a minimum API version, rollout date or account access for custom coupons.

Approved in the independent source review.

## S0215 · The Coupon object

`wiki/stripe-index.md` → `raw/stripe-api-coupons-object-2026-12-29.md`

**For “The Coupon object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 REST reference helps integrations interpret a Coupon object. It describes fixed-amount and percentage discounts on customer invoice subtotals, nullable custom calculation configuration and the extension-based `custom` coupon type (lines 37–53, 82–83 and 91–95). Request `applies_to` and `currency_options` with `expand` to include them (lines 40–50). Subscription duration covers the first charge, all charges or charges within the first specified number of months (lines 55–68). `valid` indicates whether the coupon can still be applied to a customer, with an aggregate redemption cap across customers and a redemption deadline when set (lines 73–74 and 85–98). The reference specifies no account eligibility for custom calculations.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “The Coupon object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the attribute list went directly from `currency_options` to `duration` and from `times_redeemed` to `valid` (lines 49–53 and 85–89). December 29 adds the nullable `custom` configuration object and nullable `type` enum, whose listed value `custom` identifies an extension-calculated discount (lines 52–53 and 91–95). November described `livemode=false` for test mode (lines 67–68). December says it is false for any non-live object, explicitly including sandboxes (lines 70–71). Readers can recognize custom calculation fields and should avoid identifying a specific non-live environment from that flag alone. The edits establish no rollout date, account access or change to request validation.

Approved in the independent raw coverage review.

## S0292 · The StripeDirectoryInspectResult object

`wiki/stripe-index.md` → `raw/stripe-api-directory-inspect-results-object-2026-12-29.md`

**For “The StripeDirectoryInspectResult object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference describes a Stripe Directory merchant entry and the next actions available to agents interacting with that merchant. It also describes merchant metadata and payment mechanisms referenced by those actions. The object reference specifies no caller eligibility or access conditions (lines 9–37).

Approved in the independent raw coverage review.

**What is a consequential limit or exception in “The StripeDirectoryInspectResult object” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 reference marks both agent_integration_actions and suggested_payment_mechanisms as nullable. Check each field before using it. The payment mechanism map is keyed by name and describes mechanisms referenced by the merchant’s next actions. Its presence alone does not establish payment execution (lines 15–16 and 33–34).

Approved in the independent raw coverage review.

## S0300 · The Dispute object

`wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-api.md` → `raw/stripe-api-disputes-object-2026-12-29.md`

**For “The Dispute object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe REST reference lets developers reading a `Dispute` identify the disputed charge and inspect withdrawals and reinstatements affecting their Stripe account. The disputed amount can differ from the charge, the currency must be a supported lowercase three-letter ISO code, and `payment_intent` can be null (lines 70–83, 127–128). `livemode=false` includes sandbox objects (lines 121–122). Check `evidence_details` for submission information and `status` for inquiry, dispute or appeal progress. The nullable `intended_submission_method` records intent and cannot confirm submission or a win (lines 97–116, 136–167). If `is_charge_refundable` is true, you can still refund the disputed payment. A full refund prevents further withdrawals from your Stripe account due to that dispute (lines 118–119).

Approved in the independent source review.

**What changed from November 7 to December 29 in “The Dispute object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described `Dispute.balance_transactions` as containing zero, one or two entries (lines 73–74). On December 29, 2026, it retained the description of funds withdrawn and reinstated to your Stripe account but removed the count (lines 73–74). Developers should avoid relying on the earlier two-entry maximum when reading the current reference. Both examples still show an empty array (line 14 on both dates), and the edit does not establish that larger lists occur in practice. November 7 described `livemode=false` for test mode (lines 121–122). December 29 explicitly assigns `false` to every non-live object, including sandbox objects, and retains `true` for live objects (lines 121–122). A false value alone cannot distinguish the non-live environment. Neither edit establishes a new API version, rollout or change to dispute statuses.

Approved in the independent source review.

## S0372 · Retrieve a Session

`wiki/stripe-index.md` → `raw/stripe-api-financial-connections-sessions-retrieve-2026-12-29.md`

**For “Retrieve a Session”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how an API caller retrieves a Financial Connections Session by its required string ID. A valid identifier returns the Session object and an invalid identifier raises an error (lines 7, 21–23 and 55–62). The curl example uses a secret key. Its setup creates a Customer and a Session requesting `payment_method` and `balances` with a US filter (lines 9–16). Those steps prepare the example and do not establish general caller eligibility or permission requirements for retrieval.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Retrieve a Session”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the curl example used `-u "<<YOUR_SECRET_KEY>>"` and Stripe-Version `2026-10-28.endive` (lines 21–23). On December 29, 2026, it used `-u "<<YOUR_SECRET_KEY>>:"` and `2026-12-16.endive` (lines 21–23). The example response changed from `filters.countries` with `["US"]` (November 7, lines 44–48) to `filters.country` with `"US"` (December 29, lines 44–46). Both setup examples still use `filters.countries` with `["US"]` (line 16 in both captures). The required ID and return or error conditions stayed the same (November 7, lines 57–64 and December 29, lines 55–62). The examples alone establish neither a new authentication requirement nor a version-specific filter migration rule.

Approved in the independent raw coverage review.

## S0385 · Retrieve a VerificationReport

`wiki/stripe-index.md` → `raw/stripe-api-identity-verification-reports-retrieve-2026-12-29.md`

**For “Retrieve a VerificationReport”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents retrieving an existing VerificationReport with GET /v1/identity/verification_reports/{id}. The caller must supply the report’s unique string ID. The request example uses a secret key and Stripe-Version 2026-12-16.endive. The reference specifies no account roles or eligibility rules. It returns a VerificationReport object (lines 7–14 and 62–69). The verified document result is an example (lines 17–32).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Retrieve a VerificationReport”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

From November 7 to December 29, 2026, the curl example changed from `-u "<<YOUR_SECRET_KEY>>"` to `-u "<<YOUR_SECRET_KEY>>:"` and the Stripe-Version header changed from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 13–14). The response example changed `document.address.zip` to `document.address.postal_code`, retaining `94111` (both captures, lines 30–40). These edits affect copied examples. They do not establish a new authentication requirement, a mandatory version upgrade or a runtime field rename. The retrieval path, required string ID and return type stayed the same (both captures, lines 7–12 and 62–69).

Approved in the independent raw coverage review.

## S0398 · Bulk update invoice line items

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-subscriptions-invoices.md` → `raw/stripe-api-invoice-line-item-invoices-update-lines-bulk-2026-12-29.md`

**For “Bulk update invoice line items”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference lets API callers edit multiple existing lines on a draft invoice through `POST /v1/invoices/{id}/update_lines`. Supply the invoice ID and the required `lines` array. The `2026-12-16.endive` example uses a line ID and a new description. Customer and invoice creation are setup steps for that example. `invoice_metadata` is optional. Success returns the updated Invoice and failure raises an error (lines 7, 9–26 and 204–217).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Bulk update invoice line items”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s bulk update reference said `invoice_metadata` directly set metadata for `type=subscription` lines and merged incoming data with existing metadata for `type=invoiceitem` lines (lines 204–205). On December 29, 2026, it retains the clearing instructions but drops those line-type rules (lines 212–213). Callers can no longer rely on this reference alone to determine merge behavior. The edit does not establish a runtime change. Both dates still require a draft invoice, its ID and a `lines` array, with an updated Invoice returned on success or an error otherwise (November lines 7 and 196–209, December lines 7 and 204–217). The example changes from `2026-10-28.endive` to `2026-12-16.endive`, nests invoice item and proration details under each illustrated line’s `parent.invoice_item_details` and replaces the upcoming-lines URL with an invoice-specific URL. These are example changes, with no mandatory migration stated (November lines 20–26 and 82–154, December lines 20–26 and 81–162).

Approved in the independent source review.

## S0401 · Update an invoice's line item

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-subscriptions-invoices.md` → `raw/stripe-api-invoice-line-item-update-2026-12-29.md`

**For “Update an invoice's line item”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe REST reference lets API callers update one invoice line before finalization with `POST /v1/invoices/{invoice_id}/lines/{id}`. Both the invoice ID and line item ID are required. Success returns the updated line object. Otherwise the call raises an error (lines 7, 20–24, 71–75 and 113–115). Updating `amount` propagates to the underlying Invoice Item. A negative integer in the smallest currency unit applies a customer credit. Prorations cannot have `discountable=true` (lines 7, 77–84). Incoming `metadata` sets the value directly for `parent.type=subscription_item_details` lines generated without an Invoice Item. It merges with existing line metadata when `parent.type=invoice_item_details` or `parent.subscription_item_details.invoice_item` is set, including applicable prorations (lines 89–90). Line-only `tax_amounts` accepts up to 20 amounts and cannot be set if any line has `tax_rates` or the invoice has `default_tax_rates` or uses automatic tax (lines 7 and 107–111). Integer `quantity` is slated for future deprecation in favor of non-negative `quantity_decimal` with up to 12 decimal places (lines 101–105). The `2026-12-16.endive` example sends no update fields and shows a non-live response, so it demonstrates no actual mutation (lines 20–39).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Update an invoice's line item”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s single-line update reference said incoming `metadata` directly set the value for `type=subscription` lines and merged with existing metadata for `type=invoiceitem` lines (lines 89–90). On December 29, 2026, it explains that API callers must consider Invoice Item origin when interpreting the rule. A `subscription_item_details` parent without an originating Invoice Item uses direct assignment. An `invoice_item_details` parent or a set `parent.subscription_item_details.invoice_item` means merging, including for prorations with that field set (lines 89–90). A subscription parent alone therefore cannot distinguish the two cases. The clarification does not establish a change in runtime behavior. Both dates retain the pre-finalization restriction, required invoice and line IDs, metadata clearing instructions and updated-line return contract (lines 7, 71–75, 89–90 and 113–115). The `tax_rates` link changed to the bulk-add parameter, while the 20-amount limit and exclusions for any line’s tax rates, invoice default rates or automatic tax stayed the same (both dates, lines 107–111). The curl example changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument. Neither example sends update fields or establishes a mandatory version change (both dates, lines 20–24).

Approved in the independent source review.

## S0413 · Create an invoice item

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-subscriptions-invoices.md` → `raw/stripe-api-invoiceitems-create-2026-12-29.md`

**For “Create an invoice item”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference documents `POST /v1/invoiceitems` for API callers creating an item to bill a customer. Callers can pair `subscription` with either `customer` or `customer_account`. The subscription must belong to that customer, and other subscriptions’ scheduled invoices ignore the item (lines 73–77 and 109–110). Supply `invoice` to attach the item to an existing draft, up to 250 items per invoice. Without `invoice`, the item goes to the next applicable scheduled subscription invoice. A standalone invoice includes the pending item automatically only if the caller requests inclusion when creating that invoice (lines 7 and 88–89). Success returns the created Invoice Item. Otherwise the call raises an error (lines 128–130). The `2026-12-16.endive` example supplies `customer` and `pricing[price]` and shows a non-live item with `invoice` set to null (lines 20–25 and 31–42).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create an invoice item”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe listed `customer` and `customer_account` separately and described how `subscription` restricts scheduled invoice selection. It did not explicitly address pairing either identifier with `subscription` or require matching ownership in that description (lines 73–77 and 109–110). On December 29, 2026, Stripe explicitly says API callers can use either identifier with `subscription` and must select a subscription belonging to the specified customer (lines 73–77 and 109–110). Other subscriptions’ scheduled invoices still ignore the item, and direct attachment remains limited to drafts with at most 250 items per invoice (both dates, lines 88–89 and 109–110). The curl example moves from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument. The tax settings link changes while the default and immutability conditions remain the same (both dates, lines 20–25 and 112–117). The edits clarify how to choose a matching subscription without establishing a new runtime check, rollout date or mandatory upgrade.

Approved in the independent source review.

## S0520 · Update a payment link

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-payment-links.md` → `raw/stripe-api-payment-link-update-2026-12-29.md`

**For “Update a payment link”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how an API integration updates an existing Payment Link with `POST /v1/payment_links/{id}`. The link ID is required. The secret-key cURL example uses `2026-12-16.endive` and updates metadata on a non-live link. Creating a monthly Price and link prepares that example. The operation returns the updated link (lines 9–25, 68–71, 101–102 and 283–285). The integration can list `vipps` in `payment_method_types` or pass an empty string to enable Dashboard-managed dynamic methods. The enum does not establish account eligibility or what a particular customer will see. `submit_type=pay` describes a ‘Pay’ button and `buy.stripe.com`. Setting `active=false` shows visitors a deactivation page (lines 104–105, 191–192, 235–240 and 256–272). `application_fee_amount` requires no line items with recurring prices. `application_fee_percent` and `subscription_data` each require at least one line item with a recurring price. The percentage allows 0–100 percent with up to two decimal places. Optional items can use one-time or recurring Prices, with up to 10 optional items within 20 combined line items and optional items (lines 113–117, 157–158, 169–170 and 274–275). The default `billing_address_collection=auto` collects only necessary billing information, including minimum fields for automatic tax calculation. `required` always collects the billing address. Up to three custom fields are supported, and `ui_mode=elements` excludes both `custom_fields` and `custom_text` (lines 122–138).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Update a payment link”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 Update reference adds `vipps` to the documented `payment_method_types` choices for an integration updating an existing Payment Link by its required ID. November 7, 2026 omitted it. Both allow an empty string to enable Dashboard-managed dynamic methods (November lines 101–102 and 191–239, December lines 101–102 and 191–240). For `submit_type=pay`, November described ‘Buy’ and December describes ‘Pay’. Both specify `buy.stripe.com` and retain `auto` as the default (November lines 255–271, December lines 256–272). The cURL example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument (both dates, lines 20–25). The invoice documentation link changes, while `customer_creation=if_required` still creates a Customer only when confirmation requires one, identified as subscription Sessions and payment Sessions with post-purchase invoices enabled (both dates, lines 140–147). The edits do not establish a required upgrade, Vipps eligibility, a live rollout date or a change to previously shared URLs.

Approved in the independent source review.

## S0530 · Report a refund

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-records.md` → `wiki/sources/source-stripe-payment-records.md` → `raw/stripe-api-payment-record-report-refund-report-2026-12-29.md`

**For “Report a refund”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference documents how an API caller reports that the most recent attempt on an existing Payment Record was refunded. Send `POST /v1/payment_records/{id}/report_refund` with the Payment Record ID and required `processor_details`. The reference names no account eligibility or preview condition. Its example uses `2026-12-16.endive` (lines 5–7, 11–22 and 76–82). Optional `amount` contains `currency` and a positive integer `value` in the smallest currency unit, limited to the remaining unrefunded amount. The endpoint gives no omission rule after a partial refund. Optional `initiated_at` uses Unix seconds, and `refunded` is the only listed `outcome` (lines 84–100). The result is the updated Payment Record with its latest attempt refunded. This report does not establish processor execution or funds movement (lines 7 and 102–104).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Report a refund”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe labeled `amount` an optional object but described it as a positive integer. On December 29, 2026, Stripe clarified that the caller supplies `amount.currency` and a positive integer `amount.value` in the smallest currency unit. Both requests already illustrated that structure. The cap remains the payment’s remaining unrefunded amount (November 7 and December 29, lines 19–20 and 84–85). Both references require the Payment Record ID and refund `processor_details` and return the updated record with its latest attempt refunded (both dates, lines 7, 78–82 and 102–104). The example changed from `2026-10-28.endive` to `2026-12-16.endive`, added a trailing colon to the curl credential argument and changed the timestamps. Its `amount_guaranteed.value` rose from `0` to `1000` while `amount_refunded.value` stayed `1000` (both dates, lines 13–21 and 38–45). The edits clarify the request shape without establishing a breaking migration, a new omitted-amount default or a general change in guaranteed-amount accounting.

Approved in the independent source review.

## S0534 · Reconcile a customer_balance PaymentIntent

`wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-customer-balance-reconciliation.md` → `raw/stripe-api-payment-intents-apply-customer-balance-2026-12-29.md`

**For “Reconcile a customer_balance PaymentIntent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe REST reference lets an API caller manually apply a customer’s cash balance to an existing `customer_balance` PaymentIntent through `POST /v1/payment_intents/{id}/apply_customer_balance`. The PaymentIntent ID is required. The example first creates a PaymentIntent and uses a secret key with `2026-12-16.endive` (lines 5–21 and 82–83). Optional `amount` must be a positive integer in the smallest currency unit, at most the amount remaining. Omission defaults to the remaining requested amount. For an Invoice-created PaymentIntent, Stripe says it applies the full PaymentIntent amount regardless of `amount`. Optional `currency` must be a supported lowercase three-letter ISO code (lines 85–93). The API returns a PaymentIntent. The non-live example shows `succeeded`, so check the actual returned status to determine the outcome of your request (lines 30–35, 50, 55–65, 74 and 95–97).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Reconcile a customer_balance PaymentIntent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe documented the maximum manual cash-balance `amount` as the PaymentIntent amount. On December 29, 2026, Stripe specified the amount remaining. For a partially funded `customer_balance` PaymentIntent, the caller should limit an explicit request to the outstanding amount. Both references require the PaymentIntent ID, keep `amount` optional and positive in the smallest currency unit, default omission to the remaining requested amount and say an Invoice-created PaymentIntent receives its full amount regardless of `amount`. Supported lowercase three-letter ISO `currency` remains optional (both dates, lines 5–7 and 80–97). The cURL example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive`. November’s non-live card response showed zero received and `requires_payment_method`. December’s non-live `customer_balance` response shows US bank-transfer funding, populated customer, latest charge and payment method IDs, 1000 received against 1000 requested and `succeeded` (both dates, lines 18–21, 28–35, 45–65 and 74). The edits do not establish when Stripe began enforcing the limit, how an excessive request fails, a required API version or success for an actual payment.

Approved in the independent source review.

## S0538 · Create a PaymentIntent

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payment-intents.md` → `raw/stripe-api-payment-intents-create-2026-12-29.md`

**For “Create a PaymentIntent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference shows a server using a secret key to create a PaymentIntent through `POST /v1/payment_intents`. The `2026-12-16.endive` example supplies an amount and currency and enables automatic payment methods. The reference labels amount and currency optional without demonstrating when either can be omitted. A supplied amount is a positive integer in the smallest currency unit, with a minimum of US$0.50 or equivalent and up to eight digits. Currency must be a supported lowercase three-letter ISO code (lines 5–22, 388–389, 397–398, 429–430 and 714–716). Attach a payment method and confirm to continue. `confirm=true` attempts confirmation during creation and permits Confirm API parameters. The default is `false`. Automatic confirmation permits a publishable key and requires no reconfirmation after next actions. Manual confirmation requires a secret key for each attempt and explicit server reconfirmation after actions return the Intent to `requires_confirmation` (lines 9–11 and 412–427). Supply the matching Customer ID for a Customer-attached method. Methods attached to other Customers or Accounts cannot be used in the respective model (lines 432–444 and 650–653). The caller can exclude `vipps` for this payment. For card charges, use `statement_descriptor_suffix`. A suffix over 22 characters errors, while a valid suffix that makes the complete descriptor exceed 22 characters causes truncation. `statement_descriptor` errors on card charges (lines 452–454, 614–615 and 693–703). Creation returns a PaymentIntent. The non-live example remains in `requires_payment_method` with no amount received (lines 35, 52, 80 and 714–716).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a PaymentIntent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s PaymentIntent Create reference listed `vipps` under `allowed_payment_method_types` but omitted it from `excluded_payment_method_types` (lines 376–377 and 452–621). On December 29, 2026, the caller could find `vipps` explicitly documented as an exclusion for this payment as well as an allowed value (lines 376–377, 452–454 and 614–615). November described combining a card suffix with the account prefix and listed a 22-character suffix maximum (lines 697–700). December explains the consequences. A suffix longer than 22 characters returns an error. If a valid suffix makes the complete descriptor longer than 22 characters, Stripe truncates the descriptor (lines 700–703). Both dates direct callers to use `statement_descriptor_suffix` for cards because `statement_descriptor` causes an error (November lines 690–696, December lines 693–699). The `shopeepay` label changed from Shopeepay to ShopeePay / SPayLater while the request value stayed the same (both dates, lines 334–335). The cURL example changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument (both dates, lines 16–21). Creation still defaults to `confirm=false`, and `confirm=true` still attempts immediate confirmation (both dates, lines 9–11 and 412–413). The edits document request options and overflow handling without establishing first availability, account eligibility, a required version upgrade or a successful payment.

Approved in the independent source review.

## S0543 · Retrieve a PaymentIntent

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payment-intents.md` → `raw/stripe-api-payment-intents-retrieve-2026-12-29.md`

**For “Retrieve a PaymentIntent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference documents `GET /v1/payment_intents/{id}` for an existing PaymentIntent. A valid ID returns the PaymentIntent. A client using a publishable key must include that Intent’s `client_secret` in the API query string and receives only a subset of properties (lines 7–11, 23 and 90–100). The `2026-12-16.endive` secret-key example shows a non-live Intent in `requires_payment_method`, so it demonstrates neither the client-side field subset nor a completed payment (lines 13–25, 55–60 and 84).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Retrieve a PaymentIntent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 reference corrected the `client_secret` description from “retrieve the source” on November 7, 2026 to “retrieve the PaymentIntent” (both dates, line 96). The practical rule stayed the same. Callers need a valid PaymentIntent ID, and clients using a publishable key must supply that Intent’s `client_secret` in the query string and receive only a subset of properties (both dates, lines 7–11 and 92–100). The cURL example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 23–25). The response example remained unchanged (both dates, lines 28–88). These edits establish no new access rule, minimum API version or service rollout.

Approved in the independent source review.

## S0545 · Update a PaymentIntent

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payment-intents.md` → `raw/stripe-api-payment-intents-update-2026-12-29.md`

**For “Update a PaymentIntent”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 29, 2026 reference documents `POST /v1/payment_intents/{id}` for API callers updating an existing PaymentIntent by required ID. It returns the PaymentIntent without confirming it. Changing `payment_method` always requires reconfirmation. Other changes may require it. Stripe recommends the Confirm API for combined updates and confirmation (lines 5–9, 21–24, 93–94 and 678–680). The example uses a secret key. Publishable-key callers must supply the Intent’s `client_secret` and can change an already-set `setup_future_usage` only from `on_session` to `off_session` (lines 21–24, 417–418 and 649). Methods belonging to a different Customer or Account cannot be used in the respective ownership model. With future use set, methods other than `card_present` attach to the specified Customer or Account after confirmation and required user actions. Non-wallet `card_present` uses a `generated_card` instead (lines 423–435). Callers can exclude `vipps` for this payment through `excluded_payment_method_types`. Stripe returns compatible allowed methods in `payment_method_types` (lines 96–97, 440–442 and 602–603). For card charges, `statement_descriptor` causes an error. Use `statement_descriptor_suffix`. A suffix over 22 characters causes an error, while a valid suffix that takes the complete descriptor over 22 characters causes Stripe to truncate the descriptor (lines 660–670).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Update a PaymentIntent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s PaymentIntent Update reference included `vipps` in `allowed_payment_method_types` but omitted it from `excluded_payment_method_types` (lines 384–385 and 440–609). On December 29, 2026, both inputs listed it, explicitly documenting how callers can exclude Vipps for an individual payment (lines 384–385, 440–442 and 602–603). November described the prefix combination and 22-character card suffix limit without explaining overflow (lines 664–667). December clarifies that a suffix over 22 characters causes an error, while Stripe truncates the complete descriptor if a valid suffix makes it exceed 22 characters (lines 667–670). Both dates reject `statement_descriptor` for card charges (November line 660, December line 663). Both retain updates without confirmation, mandatory reconfirmation after changing `payment_method`, and the publishable-key client secret requirement and one-way change from an already-set `on_session` to `off_session` (both dates, lines 7–9 and 417–418, November line 646, December line 649). The `shopeepay` label changed from Shopeepay to ShopeePay / SPayLater without an enum change. The cURL example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 342–343 and 21–24). These documentation changes establish neither a service rollout date nor a minimum API version or account eligibility.

Approved in the independent source review.

## S0548 · Create a payment method configuration

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-method-configurations.md` → `wiki/sources/source-stripe-payment-method-configurations.md` → `raw/stripe-api-payment-method-configurations-create-2026-12-29.md`

**For “Create a payment method configuration”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference shows an API caller using a secret key to create a payment method configuration with `POST /v1/payment_method_configurations`. Supply `name` unless `parent` is provided and `parent` unless `name` is provided. Each string is limited to 100 characters. Specify `parent` to create a child configuration. The reference does not say whether both fields are accepted together (lines 5–15, 293–296 and 310–313). Method-specific objects are optional, including `vipps` for the single-use card wallet used in Norway. Customers approve payments in the Vipps app. The field listing does not establish an account’s eligibility (lines 183–186 and 375–376). Stripe documents a configuration object as the result. The non-live response shows `Default` despite the request name `Buy Now Pay Laters`, so its name, active flag and default flag do not establish creation defaults (lines 15, 20–32, 121, 138–139 and 387–389).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a payment method configuration”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Create API parameter list went from `us_bank_account` directly to `wechat_pay` (lines 372–376). On December 29, 2026, it added `vipps` as an optional request object for the single-use card wallet used in Norway (lines 372–379). API callers now have a documented Vipps configuration input. The edit does not establish live availability, account eligibility or automatic enablement. The cURL example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 12–15). It establishes no minimum version for Vipps. Both captures require `name` unless `parent` is supplied and vice versa, limit each string to 100 characters and identify `parent` as the input for child creation (lines 293–296 and 310–313 in both). Both document the configuration object as the result (November lines 384–386, December lines 387–389).

Approved in the independent source review.

## S0552 · Update payment method configuration

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-method-configurations.md` → `wiki/sources/source-stripe-payment-method-configurations.md` → `raw/stripe-api-payment-method-configurations-update-2026-12-29.md`

**For “Update payment method configuration”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how an API caller updates an account’s existing payment method configuration using `POST /v1/payment_method_configurations/{id}`. The configuration ID is required. The caller can optionally set `active` to control use for new payments, change `name` within 100 characters and supply method-specific objects including `vipps`. Stripe returns the updated configuration (lines 11–16, 185–192, 299–302, 376–377 and 388–390). Stripe describes Vipps as a single-use card wallet used in Norway whose customers authenticate and approve payments in the app. The reference does not establish account eligibility or the effect of `active` on existing payments. The `2026-12-16.endive` example requests ACSS Debit `on`, yet its non-live response shows the method unavailable with preference and value both `off`, so it does not demonstrate successful enablement (lines 12–31 and 138–139).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Update payment method configuration”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s update reference listed `us_bank_account` immediately before `wechat_pay` (lines 373–377). On December 29, 2026, it added `vipps` between them as an optional request object for API callers updating an existing configuration (lines 373–380). The addition documents a Vipps input without establishing automatic enablement, account eligibility or live rollout. The cURL example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–15). This does not establish a minimum version for Vipps. Both references still require the configuration ID, limit the optional name to 100 characters and describe `active` in terms of new payments (both captures, lines 185–192 and 299–302). Both return the updated account configuration (November lines 385–387, December lines 388–390). The unexplained ACSS Debit request of `on` and non-live response showing unavailable and `off` also remain unchanged (both captures, lines 15–31 and 138–139).

Approved in the independent source review.

## S0562 · Create a PaymentMethod

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payment-methods.md` → `raw/stripe-api-payment-methods-create-2026-12-29.md`

**For “Create a PaymentMethod”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe documents `POST /v1/payment_methods` for an integration to create and receive a PaymentMethod. The curl example uses a secret key and `2026-12-16.endive` to create a non-live US bank PaymentMethod with `customer=null`. It demonstrates neither verification nor payment (lines 5–21, 24–66 and 457–459). The reference marks `type` optional and describes a matching hash on the returned object. For `vipps`, it lists an optional request object and says the customer authorizes payment in the Vipps app. It gives no account eligibility criteria for Vipps (lines 259–260, 427–428 and 445–446). Particular methods may require billing details. Callers providing a card number must meet PCI requirements, and Stripe strongly recommends Stripe.js (lines 112–125). Stripe recommends PaymentIntents for immediate payments and SetupIntents for future payment details. User-defined `custom` methods are excluded from both and Stripe does not process them (lines 9 and 310–311).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a PaymentMethod”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 Create reference adds `vipps` both as a `type` value and as an optional request object for Vipps details. The November 7, 2026 reference listed `us_bank_account` immediately before `wechat_pay` in both places (November lines 424–428 and 439–443, December lines 424–431 and 442–449). Integrators can now find the Vipps creation inputs and the description of customer payment authorization in the Vipps app. The edit does not establish merchant eligibility, live rollout or a minimum API version. The curl example changes its version from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument. Both examples still show the same non-live US bank PaymentMethod, and the endpoint still returns a PaymentMethod without demonstrating a completed payment (both captures lines 14–66, November lines 451–453 and December lines 457–459).

Approved in the independent source review.

## S0589 · The Plan object

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-api-plans-object.md` → `raw/stripe-api-plans-object-2026-12-29.md`

**For “The Plan object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe Plan object reference lets developers interpret a Plan’s subscription pricing and billing settings. `active` indicates whether the Plan can be used for new purchases. With the default `usage_type=licensed`, Stripe automatically bills the quantity set when adding the Plan to a subscription. With `metered`, Stripe bills total reported usage for the period. Meter events sent to the price’s attached meter are one example (lines 40–50 and 102–106). `livemode` is true only in live mode and false in a sandbox (lines 72–73). Unit amounts apply only to `per_unit` billing and use the smallest currency unit. `amount_decimal` allows up to 12 decimal places. Currency must be a supported lowercase three-letter ISO code (lines 43–47 and 58–59). To receive `tiers`, request it with `expand` on a tiered Plan. `transform_usage` cannot be combined with `tiers`. The Plan’s default trial days apply when subscribing a customer with `trial_from_plan=true` (lines 87–100). This object reference does not specify account eligibility or document a purchase operation.

Approved in the independent source review.

**What changed from November 7 to December 29 in “The Plan object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

Developers reading a Plan can now interpret `livemode=false` as covering all non-live objects, including sandbox objects. November 7, 2026 described true for live mode and false for test mode. December 29, 2026 explicitly includes sandboxes and retains true for live mode (November lines 72–73, December lines 72–73). November described `metered` as aggregating usage from usage records. December says Stripe bills total usage reported for the period and gives meter events sent to the price’s attached meter as an example. Both retain `licensed` as the default and automatically bill the quantity set when adding a licensed Plan to a subscription (November lines 102–106, December lines 102–106). The edits do not establish a new API version, a mandatory switch to meter events, removal of usage records or a service rollout.

Approved in the independent source review.

## S0631 · Create a promotion code

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-subscriptions-coupons.md` → `raw/stripe-api-promotion-codes-create-2026-12-29.md`

**For “Create a promotion code”, which action or information is documented, who can use it and under what conditions?**

The 2026-12-29 Stripe REST reference documents how an API caller creates a promotion code with `POST /v1/promotion_codes` and a required `promotion` object. The `2026-12-16.endive` example references a coupon by ID and shows a Promotion Code with `livemode=false`. The operation returns the Promotion Code object (lines 7–44, 48–49, 79–81). A caller can supply up to 500 ASCII letters, digits, dashes or underscores. The code must be unique regardless of case across active codes for a specific customer. Stripe generates one if left blank (lines 54–59). The caller can restrict use to a `customer` or an account representing the customer through `customer_account`. Each field description allows all customers when that field is unset, without explaining how the fields interact (lines 61–65). Optional `expires_at` cannot exceed the coupon’s `redeem_by` when set. Optional `max_redemptions` must be a positive integer within the coupon’s cap when set. The caller can also specify redemption `restrictions` (lines 67–77).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a promotion code”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For `POST /v1/promotion_codes`, the 2026-11-07 reference listed letters, digits and dashes for caller-supplied `code`. The 2026-12-29 reference adds underscores, so a validator following the December list should allow `_`. Both retain case-insensitive uniqueness across active codes for a specific customer, automatic generation when blank and a 500-character maximum (both dates, lines 54–59). December corrects the coupon field cited under `expires_at` from November’s `redeems_by` to `redeem_by`. The code still cannot expire after a specified coupon deadline, and its optional positive integer `max_redemptions` still cannot exceed a specified coupon cap (both dates, lines 67–71). The required `promotion` object remains unchanged (both dates, lines 48–49). The curl example moves from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument while retaining the coupon inputs and response showing `livemode=false` (both dates, lines 11–44). The captures establish neither a runtime rollout date nor a minimum API version for underscore support.

Approved in the independent source review.

## S0633 · The Promotion Code object

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-api-promotion-codes-object.md` → `raw/stripe-api-promotion-codes-object-2026-12-29.md`

**For “The Promotion Code object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe API reference documents how integrations can read a `promotion_code` object. The customer-facing `code` permits letters A–Z and a–z, digits 0–9, dashes and underscores. It must be unique regardless of case across active codes for each customer. A code can be active only if its coupon is valid (lines 36–46). `customer` identifies the customer who can use it and `customer_account` identifies the account representing that customer. Both are nullable (lines 51–55). Redemption ends at `expires_at` when set and is subject to the code’s `max_redemptions` when set and its `restrictions`. `times_redeemed` reports uses so far (lines 57–64, 69–76). The reference describes object fields and does not establish that a particular customer successfully redeemed a code.

Approved in the independent source review.

**What changed from November 7 to December 29 in “The Promotion Code object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s Promotion Code object reference listed letters A–Z and a–z, digits 0–9 and dashes as valid `code` characters. On December 29, 2026, it adds underscores while retaining case-insensitive uniqueness across active codes for each customer (both dates, line 46). Integrations reading the object should allow underscores. November described `livemode=false` for test mode. December explicitly assigns `false` to every non-live object, including sandbox objects, so `false` alone does not distinguish a sandbox from other non-live environments (both dates, line 61). These edits do not establish when runtime behavior changed or whether the Create endpoint accepts underscores in a request.

Approved in the independent source review.

## S0687 · Reserve Holds

`wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-hold.md` → `raw/stripe-api-reserve-hold-2026-12-29.md`

**For “Reserve Holds”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says Stripe or the account’s platform can create a `ReserveHold` directly. A `ReservePlan` creates holds automatically from incoming `Charges`. The hold covers part of the account’s funds until release (line 33). The reference lists create, update, retrieve and list endpoints and events for creation and updates (lines 7–31). It does not specify caller eligibility for each endpoint or a required preview version.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Reserve Holds”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 33 described a temporary hold on a merchant’s funds without identifying who created it. On December 29, 2026, line 33 specifies that a hold covers part of an account’s funds until release. It identifies Stripe and the account’s platform as direct creators and a `ReservePlan` as the automatic creator of holds from incoming `Charges`. Readers can now distinguish those origins. The endpoints and events are unchanged (both captures, lines 7–31). The wording does not establish new API permissions or a rollout date.

Approved in the independent source review.

## S0691 · Retrieve a ReserveHold

`wiki/stripe-index.md` → `raw/stripe-api-reserve-hold-retrieve-2026-12-29.md`

**For “Retrieve a ReserveHold”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says you can retrieve a ReserveHold on your own account or one of your connected accounts by supplying the Hold’s required string ID. It returns a ReserveHold object (lines 7 and 43–50). The connected-account example uses a secret key, Stripe-Version 2026-12-16.endive and the connected account’s ID in Stripe-Account (lines 12–15). The reference does not establish account eligibility or whether preview access is still required.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Retrieve a ReserveHold”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 7 said “Retrieve a ReserveHold.” On December 29, 2026, line 7 explicitly included your own account and one of your connected accounts. Both examples already used Stripe-Account for the connected account. The December curl example added a trailing colon after the secret key placeholder and changed Stripe-Version from 2026-10-28.endive to 2026-12-16.endive (both captures, lines 12–15). The required string ID and ReserveHold return type stayed the same (both captures, lines 43–50). The edit clarifies which accounts the lookup covers without establishing expanded access, removal of preview restrictions or a new mandatory API version.

Approved in the independent raw coverage review.

## S0696 · List ReservePlans

`wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-plan-list.md` → `raw/stripe-api-reserve-plan-list-2026-12-29.md`

**For “List ReservePlans”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents listing ReservePlans on your own account or one of your connected accounts, newest first. The connected-account example uses a secret key, the account ID in `Stripe-Account` and `2026-12-16.endive`. It does not establish account eligibility or a minimum API version (lines 7–15). You can filter by `destination` or `status`. Omitting either includes all values for that filter. An `active` plan can reserve funds from eligible charges but may have paused collection at or above `collection_threshold`. The reference describes manually `disabled` and automatically `expired` plans as no longer reserving funds with associated funds released (lines 66–73 and 84–94). Cursor pagination returns up to `limit` plans in `data`, with a default of 10 and a range of 1–100. An empty array indicates no more plans are available (lines 75–82 and 96–98).

Approved in the independent source review.

**What changed from November 7 to December 29 in “List ReservePlans”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 88 described an `active` ReservePlan as reserving funds. On December 29, 2026, line 88 says the plan can reserve funds from eligible charges and remains active even when collection pauses at or above `collection_threshold`. Callers therefore cannot use `status=active` alone to confirm ongoing collection. November referred to previously created plans. December explicitly covers your account or one connected account. Both return newest first and show `Stripe-Account` in the connected-account example (both dates, lines 7–15). The curl example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 13–14). The edits do not establish new account eligibility, a mandatory upgrade or a rollout date. Filter choices, omitted-filter behavior, pagination and the meanings of `disabled` and `expired` remain unchanged (both dates, lines 66–87 and 90–98).

Approved in the independent source review.

## S0698 · Retrieve a ReservePlan

`wiki/stripe-index.md` → `raw/stripe-api-reserve-plan-retrieve-2026-12-29.md`

**For “Retrieve a ReservePlan”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe documents retrieving a ReservePlan on your own account or one of your connected accounts (line 7). Supply the required string `id` identifying the plan (lines 42–43). The operation returns a ReservePlan object (line 47). The connected-account example uses `Stripe-Account` with the connected account’s ID and `Stripe-Version` set to `2026-12-16.endive` (lines 12–15). The reference does not establish account eligibility or general availability.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Retrieve a ReservePlan”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 7 simply said “Retrieve a ReservePlan.” On December 29, 2026, line 7 explicitly covers your own account or one of your connected accounts. Both examples already show the connected-account header (line 15). The December curl example adds a trailing colon to the secret-key placeholder and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 13–14). The required string `id` and ReservePlan return remain unchanged (both captures, lines 42–47). The clarification identifies which account’s plan you can request without establishing expanded eligibility, removal of preview restrictions or a mandatory version upgrade.

Approved in the independent raw coverage review.

## S0702 · List ReserveReleases

`wiki/stripe-index.md` → `raw/stripe-api-reserve-release-list-2026-12-29.md`

**For “List ReserveReleases”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents GET /v1/reserve/releases for listing releases on your own account or one of your connected accounts, newest first (lines 7–16). You can filter by supported lowercase three-letter ISO currency code, Hold ID or Plan ID and paginate with object ID cursors. The limit is 1–100 and defaults to 10 (lines 58–76). The data array is empty when no more releases are available (line 80). This operation reference does not establish account eligibility or live availability.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “List ReserveReleases”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 7 described previously created ReserveReleases. On December 29, 2026, line 7 explicitly identified your own account or one of your connected accounts. Both retained newest-first ordering. The curl example added a trailing colon after the secret-key placeholder and changed Stripe-Version from 2026-10-28.endive to 2026-12-16.endive (both captures, lines 13–14). The filters, pagination and return rules remained unchanged (both captures, lines 58–80). In both examples the requested Plan ID differs from the returned non-null Plan ID, and another release has a null Plan ID (lines 15, 37 and 50). The edits clarify documented scope without establishing expanded access, a new minimum API version or a change to filtering behavior.

Approved in the independent raw coverage review.

## S0704 · Retrieve a ReserveRelease

`wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-release-retrieve.md` → `raw/stripe-api-reserve-release-retrieve-2026-12-29.md`

**For “Retrieve a ReserveRelease”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference documents retrieval on your own account or, as a platform, on one of your connected accounts. Supply the required string `id` of the `ReserveRelease` to `GET /v1/reserve/releases/{id}`. The operation returns that `ReserveRelease` object (lines 7, 12 and 36–43). The curl example uses a secret key and `2026-12-16.endive` (lines 11–15). This reference does not specify preview eligibility or establish that the example version is required.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Retrieve a ReserveRelease”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said only to retrieve a `ReserveRelease` (line 7). On December 29, 2026, it explicitly documented retrieval on your own account or one of your connected accounts (line 7). Both references require the release’s string `id` and return a `ReserveRelease` object (both dates, lines 36–43). The curl example adds a trailing colon after the secret key and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 12–14). The edit clarifies which accounts the lookup covers without establishing a change in access rights, preview eligibility or minimum API version.

Approved in the independent source review.

## S0714 · Create a SetupIntent

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-payment-intents.md` → `raw/stripe-api-setup-intents-create-2026-12-29.md`

**For “Create a SetupIntent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe REST reference documents `POST /v1/setup_intents` for an integration preparing a payment method for future charges. Attach a method and confirm to collect any required permissions. `confirm=true` attempts immediate confirmation and defaults to `false`. Only `confirm=true` permits `mandate_data` and `return_url`. The `2026-12-16.endive` secret-key example returns a non-live SetupIntent in `requires_payment_method` with no mandate, so creation alone does not establish successful setup (lines 5–17, 38–56, 370–376, 576–577, 602–603 and 622–624). With `customer` or `customer_account`, successful setup normally attaches the method to the specified Customer or Account. Methods attached to another owner of the corresponding type cannot be used. Only the in-context Stripe Account’s own money movement qualifies for `attach_to_self`, which cannot be `true` for Customer setup (lines 362–365 and 378–386). The caller can exclude `vipps`, configure Radar with optional `radar_options` and populate `single_use` for listed methods including `nz_bank_account`. A single-use mandate is generated only after successful completion. `usage` defaults to `off_session` (lines 391–393, 553–554, 599–600 and 605–617).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a SetupIntent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 Create reference adds `nz_bank_account` to the methods eligible for `single_use`. On November 7, 2026, it was already listed for allowed and excluded methods but absent from the single-use list. On both dates, the caller must populate `single_use` for this flow and the SetupIntent generates the mandate after successful completion (November lines 242–243, 484–485 and 599–602, December lines 242–243, 484–485 and 605–608). Callers can now find `vipps` explicitly listed for exclusion from a SetupIntent. November listed it only among allowed methods (November lines 350–351 and 391–560, December lines 350–351, 391–393 and 553–554). December adds optional `radar_options` for Radar configuration (November lines 593–597, December lines 596–603) and clarifies that `on_behalf_of` identifies the account for which the SetupIntent is created. November described the account ID as created for the SetupIntent (November lines 579–580, December lines 582–583). The `shopeepay` label changed from Shopeepay to ShopeePay / SPayLater without changing the enum (both dates, lines 308–309). The cURL example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 14–17). Immediate confirmation remains optional and defaults to `false`. Customer and Account ownership restrictions are unchanged (both dates, lines 362–386). The edits do not establish first availability, account eligibility or a minimum API version.

Approved in the independent source review.

## S0718 · Update a SetupIntent

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-payment-intents.md` → `raw/stripe-api-setup-intents-update-2026-12-29.md`

**For “Update a SetupIntent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe REST reference documents `POST /v1/setup_intents/{id}` for an API caller to update an existing SetupIntent and receive the SetupIntent object. The ID is required. The secret-key example first creates a SetupIntent with automatic payment methods enabled, then updates metadata only. Its non-live response shows `requires_payment_method` and no latest attempt, so it does not demonstrate successful setup (lines 5–23, 39–47, 59–67 and 589–591). Callers can limit which methods Stripe considers with `allowed_payment_method_types` or exclude methods such as `vipps` with `excluded_payment_method_types` (lines 69–70, 387–388 and 549–550). Supply a `payment_method` ID to attach an existing method, an empty string to clear the field to null, or `payment_method_data` to create and set a method. Empty metadata values remove individual keys, and an empty `metadata` value removes all keys (lines 572–584). With `customer` or `customer_account`, successful setup normally attaches the method to that Customer or Account. Methods attached to another Customer or Account are barred under the corresponding ownership model. `attach_to_self` is only for the in-context Stripe Account’s own money movement. It cannot be `true` for Customer setup and defaults to `false` when attaching to a Customer (lines 369–382).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Update a SetupIntent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s SetupIntent Update reference listed `vipps` in `allowed_payment_method_types` but omitted it from `excluded_payment_method_types` (lines 69–70, 357–358 and 387–556). On December 29, 2026, it lists `vipps` in both inputs. API callers now have explicit documentation for excluding Vipps from an individual SetupIntent (lines 69–70, 357–358, 387–388 and 549–550). Both captures require the SetupIntent ID, limit offered candidates to the supplied allowed list and retain the same Customer, Account and `attach_to_self` restrictions (both dates, lines 66–70 and 369–382). The description of `shopeepay` changed from Shopeepay to ShopeePay / SPayLater without changing the enum (both dates, lines 315–316). The metadata-only cURL example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 19–22). Neither example tests Vipps exclusions. The edits establish no minimum API version, rollout date or eligibility for a particular account.

Approved in the independent source review.

## S0725 · Shared Payment Issued Tokens

`wiki/stripe-index.md` → `wiki/concepts/stripe-shared-payment-tokens.md` → `wiki/sources/source-stripe-api-shared-payment-issued-token.md` → `raw/stripe-api-shared-payment-issued-token-2026-12-29.md`

**For “Shared Payment Issued Tokens”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference lists Create, Retrieve and Revoke for `SharedPaymentIssuedToken` (lines 9–19). The issuer creates a limited-use reference to its account’s `PaymentMethod` on its server. Once the issuer shares it with another Stripe account, that seller can process a payment on Stripe with the issuer’s `PaymentMethod` or forward a usable credential for off-Stripe processing (line 21). For referral fee conditions, consult the separate December 29, 2026 private preview guide, Collect referral fees with shared payment tokens.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Shared Payment Issued Tokens”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026, line 21 said a `SharedPaymentIssuedToken` could be created with a secret key. December 29, 2026, line 21 specifies that the issuer creates it on its server and drops the explicit description of the forwarded credential as created against the original `PaymentMethod`. Both captures retain the limited-use reference and let the recipient Stripe account process a payment on Stripe with the issuer’s `PaymentMethod` or forward a usable credential for off-Stripe processing (line 21 in both). Create, Retrieve and Revoke remain unchanged in both endpoint lists (lines 9–19). The revised wording establishes no change to authentication requirements or credential generation and introduces no new processing route.

Approved in the independent source review.

## S0726 · Create a SharedPaymentIssuedToken

`wiki/stripe-index.md` → `wiki/concepts/stripe-shared-payment-tokens.md` → `wiki/sources/source-stripe-shared-payment-tokens.md` → `raw/stripe-api-shared-payment-issued-token-create-2026-12-29.md`

**For “Create a SharedPaymentIssuedToken”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how an issuing agent creates a `SharedPaymentIssuedToken` through `POST /v1/shared_payment/issued_tokens`. Supply `usage_limits`. `payment_method` is optional and `seller_details` is conditionally required, but the reference does not identify the condition (lines 16–26 and 61–70). The `2026-12-16.endive` secret-key example first creates a US bank account PaymentMethod and sends all three fields, including currency, expiration and maximum amount. Those example steps do not establish general account or payment-method eligibility (lines 9–26). Optional `setup_future_usage=on_session` signals intended reuse with the customer present, and optional `shared_metadata` is visible by default to the recipient (lines 72–79). The API returns the created token. The non-live example shows an active token with zero captured, so issuance does not establish a successful payment (lines 29–59 and 81–83).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a SharedPaymentIssuedToken”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the issuer Create reference required `payment_method`, `seller_details` and `usage_limits` (lines 63–70). On December 29, 2026, it lists `payment_method` as optional and `seller_details` as conditionally required while still requiring `usage_limits` (lines 63–70). Issuers should distinguish these documented requirements when checking requests. The December text gives no seller-details trigger or rules for successful omission. Both examples send all three fields, although the curl version changes from `2026-10-28.endive` to `2026-12-16.endive` and the secret-key argument gains a trailing colon (both dates, lines 19–26). Both references retain recipient visibility by default for `shared_metadata` and return the created token (both dates, lines 78–83). The edits do not establish when runtime validation changed or whether any particular account can omit either field.

Approved in the independent source review.

## S0729 · Revoke a SharedPaymentIssuedToken

`wiki/stripe-index.md` → `raw/stripe-api-shared-payment-issued-token-revoke-2026-12-29.md`

**For “Revoke a SharedPaymentIssuedToken”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents the issuing agent's operation to revoke a SharedPaymentIssuedToken. Supply the required string token ID in POST /v1/shared_payment/issued_tokens/{id}/revoke. The request example uses a secret key and Stripe-Version 2026-12-16.endive (lines 5–14 and 49–52). The operation returns the revoked issued token (lines 54–56). The non-live example shows status deactivated and deactivated_reason revoked (lines 21–26 and 34). The reference does not specify account eligibility or eligible starting states.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Revoke a SharedPaymentIssuedToken”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the curl example used `-u "<<YOUR_SECRET_KEY>>"` and Stripe-Version `2026-10-28.endive`. On December 29, 2026, it used `-u "<<YOUR_SECRET_KEY>>:"` and `2026-12-16.endive` (both captures, lines 12–14). The non-live response example changed `status` from `revoked` to `deactivated`, while `deactivated_reason` remained `revoked` (both captures, lines 23–26 and 34). Readers matching the December example should distinguish the token state from the reason for that state. Both captures retain the same POST route, required string ID and return description (lines 12 and 49–56). These example edits do not establish a runtime transition, a new authentication requirement or a mandatory version upgrade.

Approved in the independent raw coverage review.

## S0867 · List all Locations

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-api-terminal-locations-list.md` → `raw/stripe-api-terminal-locations-list-2026-12-29.md`

**For “List all Locations”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe Terminal reference documents `GET /v1/terminal/locations` for API callers. Supply the optional string `device_deploy_group` to restrict the list to Locations matching a DeviceDeployGroup ID. The example uses a secret key and `Stripe-Version` `2026-12-16.endive`. The reference specifies no account eligibility rule or minimum version for the filter (lines 5–15 and 45–48). Use `ending_before` for the previous page or `starting_after` for the next. The optional `limit` accepts 1–100 Locations and defaults to 10. The response’s `data` array contains up to that many Locations and is empty when no more are available (lines 50–61).

Approved in the independent source review.

**What changed from November 7 to December 29 in “List all Locations”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe Terminal Location list reference documented only pagination cursors and `limit` (lines 45–54). On December 29, 2026, it added `device_deploy_group`, an optional string that lets API callers narrow `GET /v1/terminal/locations` results by DeviceDeployGroup ID (lines 12 and 45–57). Both captures retain the 1–100 Location limit, default of 10, cursor directions and empty `data` array when no more Locations are available (November lines 47–58, December lines 50–61). The curl example added a trailing colon after the secret key and switched from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 12–15). Neither example uses the filter. The comparison establishes no minimum API version, change in account access or live rollout date.

Approved in the independent source review.

## S0868 · The Location object

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-api-terminal-locations-object.md` → `raw/stripe-api-terminal-locations-object-2026-12-29.md`

**For “The Location object”, which action or information is documented, who can use it and under what conditions?**

Developers reading a Stripe Terminal `terminal.location` object can use `livemode` to distinguish live from non-live Locations. Only live objects return `true`. A `false` value includes sandbox objects and cannot identify test mode alone (December 29, 2026, lines 29–33 and 62–63). When populated, `device_deploy_group_details` maps device types to deploy group IDs and `device_deploy_groups` lists groups as strings. Both fields are nullable. The separate nullable `configuration_overrides` ID identifies the configuration for all readers at that Location (lines 44–51). The nullable Kana and Kanji address variants are Japan-only (lines 35–42). This object reference describes attributes and specifies no account eligibility or permissions for assigning groups.

Approved in the independent source review.

**What changed from November 7 to December 29 in “The Location object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Location reference said `livemode` was `true` in live mode and `false` in test mode (lines 56–57). On December 29, 2026, it retained `true` for live mode and explicitly described `false` for all other cases, including sandboxes (lines 62–63). Developers therefore cannot use `false` alone to identify test mode. December also added a nullable `device_deploy_group_details` map from device type to deploy group ID and a nullable `device_deploy_groups` string array to the documented attributes (December lines 44–54, November lines 44–48). The Japan-only restriction on Kana and Kanji addresses remained unchanged (both captures, lines 38–42). The edits establish neither a runtime rollout date nor new request fields for creating or updating Locations.

Approved in the independent source review.

## S0870 · Update a Location

`wiki/stripe-index.md` → `raw/stripe-api-terminal-locations-update-2026-12-29.md`

**For “Update a Location”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how an API caller updates an existing Terminal Location by supplying its required ID and the parameters to change. Omitted parameters remain unchanged, and a valid identifier returns the updated Location (lines 7, 47–48 and 80–82). The example creates a Location first and uses a secret key, without specifying account eligibility (lines 9–22). Changing country requires creating a new Location and re-registering existing readers. Kana and Kanji address and name variants are Japan-only (lines 50–57 and 68–72). The optional configuration ID applies to all readers at the Location. Device deploy groups are an optional string array (lines 59–63). Posting an empty value to a metadata key removes that key, and posting an empty value to metadata removes all keys (lines 74–75).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Update a Location”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the parameter list went directly from `configuration_overrides` to `display_name` (lines 59–63). On December 29, 2026, it added optional `device_deploy_groups` as an array of strings between them (lines 59–66). This documents an additional update input without specifying deployment effects, eligibility or when support began. The curl example changed `<<YOUR_SECRET_KEY>>` to `<<YOUR_SECRET_KEY>>:` and `2026-10-28.endive` to `2026-12-16.endive` (lines 20–21 in both captures). These example edits establish no new authentication or minimum-version requirement. Both captures preserve omitted parameters and require a new Location and reader re-registration for a country change (lines 7 and 51).

Approved in the independent raw coverage review.

## S0872 · Create an Onboarding Link

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-tap-to-pay.md` → `raw/stripe-api-terminal-onboarding-link-create-2026-12-29.md`

**For “Create an Onboarding Link”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents a 30-minute window from link creation to use the Tap to Pay on iPhone redirect. An API caller sends `POST /v1/terminal/onboarding_links` with required `link_options` and `link_type`. The only listed type is `apple_terms_and_conditions`. The caller can supply `on_behalf_of` to identify the Stripe account for which to generate the link (lines 5–17 and 36–47). The `2026-12-16.endive` example uses a secret key, `allow_relinking=true` and a merchant display name. It does not establish nested field requiredness or account eligibility. Success returns an `OnboardingLink` with a `redirect_url` and does not confirm that the user accepted Apple’s terms or completed onboarding (lines 7, 9–34 and 49–51).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create an Onboarding Link”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described the Tap to Pay on iPhone redirect without giving a lifetime. On December 29, 2026, Stripe explicitly says the returned URL expires 30 minutes after creation. The caller should direct the user to the returned URL within that window. The captures do not establish when expiration began (line 7 in each). Both require `link_options` and `link_type`, list only `apple_terms_and_conditions`, allow `on_behalf_of` to identify the target Stripe account and return an `OnboardingLink` on successful creation (lines 36–51 in each). The December curl example adds a trailing colon after the secret key and changes the Stripe version from `2026-10-28.endive` to `2026-12-16.endive`. The sample redirect host changes from `register.apple.com` to `business.apple.com` (November 7 and December 29, lines 13–14 and 32). Those example changes establish neither a mandatory version migration nor a guaranteed redirect host.

Approved in the independent source review.

## S0874 · Readers

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-api-terminal-readers.md` → `raw/stripe-api-terminal-readers-2026-12-29.md`

**For “Readers”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe Terminal Readers reference lets developers look up API operations for managing physical readers that accept payment details, sending reader actions and simulating interactions through test helpers (L7–91, L113). It distinguishes updates, failure and success for actions sent to a reader from deferral, failure and success for a reader’s asset deployment (L93–111). Only `terminal.reader.deployment_succeeded` among the deployment events reports successful deployment (L104–111). The index specifies no account eligibility, required capability or API version for these events.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Readers”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Readers reference listed only `terminal.reader.action_failed`, `terminal.reader.action_succeeded` and `terminal.reader.action_updated` under Events (L93–105). On December 29, 2026, it retained those events and added `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed` and `terminal.reader.deployment_succeeded` (L93–114). Developers can now identify which documented event reports each reader asset deployment outcome separately from reader action status. The endpoint list is identical (both dates L7–91). The edit establishes neither a change to request validation nor when any account began receiving these events.

Approved in the independent source review.

## S0884 · List all Readers

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-api-terminal-readers-list.md` → `raw/stripe-api-terminal-readers-list-2026-12-29.md`

**For “List all Readers”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how a Stripe API caller can use `GET /v1/terminal/readers` to list Terminal `Reader` objects. The example authenticates with a secret key and specifies `2026-12-16.endive` (L5–15). All listed parameters are optional. Callers can filter by deployment details, device deploy group, device type including five Devkit values, location ID, serial number or `online` or `offline` status (L45–128, L136–149). `limit` accepts 1–100 readers and defaults to 10. `ending_before` retrieves the previous page and `starting_after` the next. The response contains up to `limit` readers in `data`, with an empty array when no more are available (L130–134, L142–143, L151–153). The reference specifies no account eligibility or preview conditions.

Approved in the independent source review.

**What changed from November 7 to December 29 in “List all Readers”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the List Readers REST reference omitted deployment filters and Devkit device types (L45–109). On December 29, 2026, it documents optional `deployment_details` (object) and `device_deploy_group` (string) filters and adds `stripe_s700_devkit`, `stripe_s710_devkit`, `stripe_t600_devkit`, `verifone_ux700_devkit` and `verifone_v660p_devkit` to `device_type` (L47–54, L95–128). API callers can use these documented request options to narrow fleet queries. The location ID, serial number and online or offline status filters remain unchanged, as do cursor pagination, the 1–100 reader limit, its default of 10 and the empty `data` array when no more readers are available (November L111–134, December L130–153). The curl example adds a trailing colon to the secret-key argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (both L11–15). These edits establish neither a minimum required version nor live availability for any account.

Approved in the independent source review.

## S0898 · Advance a test clock

`wiki/stripe-index.md` → `wiki/concepts/stripe-billing-test-clocks.md` → `wiki/sources/source-stripe-api-test-clocks-advance.md` → `raw/stripe-api-test-clocks-advance-2026-12-29.md`

**For “Advance a test clock”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference documents how an API caller advances an existing test clock using `POST /v1/test_helpers/test_clocks/{id}/advance`. Supply the required clock `id` and a `frozen_time` later than its current frozen time. With subscriptions, advance at most two intervals of the shortest subscription. The six-year (72-month) maximum applies only when the clock has no subscriptions, subscription schedules or other recurring billing objects. The reference gives no separate maximum for schedules or other recurring objects without subscriptions (lines 13–22 and 40–46). Success returns a `TestClock` in `advancing`, and completion occurs when its status changes to `ready`. Otherwise the call raises an error (lines 7 and 48–50). The example uses a secret key, `2026-12-16.endive` and a non-live clock (lines 19–21 and 33–36). It establishes no additional account eligibility or version requirement.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Advance a test clock”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe documented a two-year maximum for a test clock without subscriptions. On December 29, 2026, it documented a six-year (72-month) maximum when the clock has no subscriptions, subscription schedules or other recurring billing objects. API callers must therefore check for all three before relying on the longer window. Neither passage specifies a separate December maximum for schedules or other recurring objects without subscriptions. Both require the clock `id` and a future `frozen_time` and retain the two-interval limit based on the shortest subscription (both captures, lines 42–46). The unchanged example’s advance exceeds the November two-year limit but fits the December window if no recurring billing objects are present (both captures, lines 13–14 and 19–36). The curl example moves from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the credential. The prose lowercases `Advancing` and `Ready`. Success still starts advancement, and readiness still establishes completion (both captures, lines 7, 20–21, 36 and 50). The captures establish no rollout date, mandatory version upgrade or successful execution of the example.

Approved in the independent source review.

## S1010 · Create a Meter Event with synchronous validation

`wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-recording-usage-api.md` → `raw/stripe-api-v2-billing-meter-events-create-2026-12-29.md`

**For “Create a Meter Event with synchronous validation”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe reference documents how an API caller reports customer usage with `POST /v2/billing/meter_events`. The meter must exist and be active. Supply its `event_name` and a `payload` containing a customer reference and numeric value under the meter’s configured keys, which default to `stripe_customer_id` and `value` (lines 12–23, 45–49 and 65–70). Stripe generates an omitted `identifier` and enforces rolling 24-hour uniqueness. The optional `timestamp` defaults to now and must be within the past 35 calendar days or up to 5 minutes ahead (lines 51–55). Live mode supports up to 1,000 events per second. Use streams for higher rates and avoid concurrent submissions for the same customer and meter, which can return HTTP 409 (lines 7 and 71). Stripe validates synchronously and returns a Meter Event, but processing is asynchronous. The non-live example does not confirm aggregation or invoice inclusion (lines 7, 26–41 and 57–59).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create a Meter Event with synchronous validation”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The November 7, 2026 v2 Create Meter Event reference said `payload_invalid_value` required a positive integer. The December 29, 2026 reference says the value must be a number (both, line 68). Callers should no longer cite that error row as requiring positive integers. The edit does not establish a service rollout or guarantee acceptance of particular decimal or negative values. The example `Stripe-Version` changed from `2026-10-28.endive` to `2026-12-16.endive`, without establishing a required upgrade (both, line 14). The payload link now points to meter configuration attributes instead of usage-recording overrides. The required event name, configured customer and value keys and their defaults are unchanged (both, lines 45–49). Both captures require an existing active meter, retain synchronous validation and asynchronous processing, state up to 1,000 events per second in live mode and prohibit concurrent submissions for the same customer and meter (both, lines 7, 65–67 and 71).

Approved in the independent source review.

## S1012 · Account Links

`wiki/stripe-index.md` → `raw/stripe-api-v2-core-account-links-2026-12-29.md`

**For “Account Links”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Account Links reference identifies POST /v2/core/account_links as the creation operation (lines 9–11). A platform creates a temporary, single-use URL that an account can use to collect or update required information through a Stripe-hosted flow or access its Stripe-hosted Dashboard (line 13). The overview does not specify account eligibility or an expiry interval.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Account Links”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 13 described a platform creating a temporary, single-use URL for an account to collect or update required information through a Stripe-hosted flow. On December 29, 2026, line 13 retained that purpose and added access to the account’s Stripe-hosted Dashboard. Both captures list the same POST /v2/core/account_links operation (lines 9–11). The edit documents an additional purpose without establishing a rollout date, a change in eligibility or a change in link lifetime.

Approved in the independent raw coverage review.

## S1015 · Account Tokens

`wiki/stripe-index.md` → `raw/stripe-api-v2-core-account-tokens-2026-12-29.md`

**For “Account Tokens”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Accounts v2 overview lists POST /v2/core/account_tokens for creation and GET /v2/core/account_tokens/:id for retrieval (lines 9–15). An Account Token is single-use and tokenizes an account’s `contact_email`, `display_name`, `contact_phone` and `identity`. Anyone creating one must use a live publishable key in live mode and may use either a secret or publishable key in a sandbox (line 17). The overview does not specify eligible account types or retrieval-key requirements.

PASS · Pass. December 29 lines 9–15 identify the creation and retrieval routes. Line 17 confirms single use, all four fields and the environment-specific creation keys. The overview specifies neither account eligibility nor retrieval keys. All three quotes match line 17.

**What changed from November 7 to December 29 in “Account Tokens”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 17 described single use and listed contact_email, display_name, contact_phone and identity without specifying creation keys. On December 29, 2026, line 17 formatted those same fields as code and added the requirement to use a live publishable key for live creation and the choice of a secret or publishable key in a sandbox. The creation and retrieval routes stayed the same (both captures, lines 9–15). The edit makes key selection explicit in the overview and does not establish a change in API enforcement or retrieval permissions.

PASS · Pass. Both captures at lines 9–15 and 17 confirm unchanged routes, single use and field coverage. December adds code formatting and explicit creation-key guidance without establishing a change in enforcement or retrieval permissions. The Create source at lines 14–21 and 31, Object source at line 14 and concept at lines 74–84 support the routing decision. The proposed navigation points directly to the December 29 overview.

## S1027 · Claimable Sandboxes

`wiki/stripe-index.md` → `raw/stripe-api-v2-core-claimable-sandboxes-2026-12-29.md`

**For “Claimable Sandboxes”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 API overview lists creation, retrieval and onboarding link renewal (L9–19). A user can follow an onboarding link to claim the sandbox into a new or existing Stripe account. The creator can prefill an email address, sandbox name and country (L21). The overview does not specify who qualifies for API access.

Approved in the independent raw coverage review.

**What is a consequential limit or exception in “Claimable Sandboxes” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 API overview gives users 60 days to claim a sandbox. The user must complete the claim through the onboarding link before the deadline to avoid deletion of the unclaimed sandbox (L21). The listed renewal operation applies to the onboarding link (L17–19). The overview gives no basis for treating renewal as an extension of the sandbox deadline.

Approved in the independent raw coverage review.

## S1028 · Create a Claimable Sandbox

`wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-api-v2-core-claimable-sandboxes-create.md` → `raw/stripe-api-v2-core-claimable-sandboxes-create-2026-12-29.md`

**For “Create a Claimable Sandbox”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents `POST /v2/core/claimable_sandboxes` for a platform calling from an app-managed sandbox associated with a claimable sandbox Stripe App. Supply `enable_mcp_access`, `onboarding_link_details` and `prefill`. The example uses `2026-12-16.endive`. Stripe returns a Claimable Sandbox object with an onboarding link that lets the user edit prefilled values and claim the sandbox into a new or existing Stripe account. The example response is still `unclaimed`. (L7–26, L33–44, L85–86, L92–99, L110–118)

Approved in the independent source review.

**What is a consequential limit or exception in “Create a Claimable Sandbox” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 reference says a platform’s associated app-managed sandbox defaults to `public` when creating a claimable sandbox. Configure a published app version or explicitly select `testing` with an external test version. A missing selected version causes HTTP 400. Once the account reaches its testing channel live mode installation limit, it cannot provision more testing-channel sandboxes. Distinguish that failure from the rolling 30-day creation quota (HTTP 400) and separate public and testing creation rate limits (HTTP 429). For an idempotent retry, preserve the original parameters to avoid HTTP 409. (L101–108, L118–125)

Approved in the independent source review.

## S1029 · Claimable Sandbox event types

`wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-api-v2-core-claimable-sandboxes-event-types.md` → `raw/stripe-api-v2-core-claimable-sandboxes-event-types-2026-12-29.md`

**For “Claimable Sandbox event types”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe API v2 reference lists public thin events for integrations tracking claimable sandbox creation, claim, updates, impending expiry and expiry. Because the payload is unversioned, the receiving integration must fetch the versioned event from the API or retrieve the sandbox’s current state during processing. The reference does not specify account eligibility. (L7, L9–15)

Approved in the independent source review.

**What is a consequential limit or exception in “Claimable Sandbox event types” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Stripe API v2 reference distinguishes `v2.core.claimable_sandbox.expiring`, which signals that the sandbox expires in seven days, from `v2.core.claimable_sandbox.expired`, which signals actual expiry. Treat the first as advance warning. When processing either unversioned thin event, fetch the versioned event from the API or retrieve the sandbox’s current state. (L7, L13–14)

Approved in the independent source review.

## S1030 · The Claimable Sandbox object

`wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-api-v2-core-claimable-sandboxes-object.md` → `raw/stripe-api-v2-core-claimable-sandboxes-object-2026-12-29.md`

**For “The Claimable Sandbox object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe API v2 Core reference describes how an integration reads a `v2.core.claimable_sandbox` object. A user can claim an `unclaimed` sandbox and edit its prefilled values during the claim. `owner_details` is null until the claim. At `claimed` or `live`, `claimed_at` is set and the sandbox’s `expires_at` is null. `live` indicates that the live mode owner account has completed onboarding and is ready to go live. Use `livemode` separately to identify the object’s live or test environment. The reference does not establish platform eligibility or rollout. (L39–46, L54–73, L78–91)

Approved in the independent source review.

**What is a consequential limit or exception in “The Claimable Sandbox object” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Stripe API v2 Core reference says a user can no longer claim an `expired` sandbox. Integrations should check `status` before offering a claim and handle null `onboarding_link_details` for both `expired` and `live`. At `live`, the live mode owner account has completed onboarding and is ready to go live. This state is terminal, so integrations should expect no further updates to the claimable sandbox. The `livemode` flag alone identifies the object’s environment and does not establish onboarding completion. (L63–70, L78–91)

Approved in the independent source review.

## S1031 · Renew a Claimable Sandbox Onboarding Link

`wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link.md` → `raw/stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link-2026-12-29.md`

**For “Renew a Claimable Sandbox Onboarding Link”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe API v2 reference documents how a platform renews an onboarding link for a claimable sandbox in `unclaimed` or `claimed` status. The platform calls `POST /v2/core/claimable_sandboxes/{id}/renew_onboarding_link`. The example authenticates with the managed app sandbox key and uses `2026-12-16.endive`. Renewal invalidates the old link and returns a Claimable Sandbox object whose `onboarding_link_details.url` supplies the replacement. (L7–19, L25–36, L57–59)

Approved in the independent source review.

**What is a consequential limit or exception in “Renew a Claimable Sandbox Onboarding Link” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 reference warns that renewal invalidates the existing onboarding link. The platform should use the returned `onboarding_link_details.url` for the user. Renew only when the sandbox is `unclaimed` or `claimed`. Other states produce HTTP 400 with `claimable_sandbox_cannot_renew_link`. Omitting `onboarding_link_details` reuses existing details, and omitted URL fields retain their values even when other fields are updated. (L7, L32–36, L52–65)

Approved in the independent source review.

## S1032 · Retrieve a Claimable Sandbox

`wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-api-v2-core-claimable-sandboxes-retrieve.md` → `raw/stripe-api-v2-core-claimable-sandboxes-retrieve-2026-12-29.md`

**For “Retrieve a Claimable Sandbox”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how a platform retrieves a Claimable Sandbox object using the unique ID returned by its creation request. The `GET /v2/core/claimable_sandboxes/{id}` example authenticates with the managed app sandbox key and uses `2026-12-16.endive`. The operation returns the corresponding sandbox information. The example does not establish general access eligibility (L7–15, L55–57).

Approved in the independent source review.

**What is a consequential limit or exception in “Retrieve a Claimable Sandbox” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 reference documents an optional `include` array value of `sandbox_details.api_keys` for platforms retrieving a previously created claimable sandbox. The `2026-12-16.endive` example omits `include` and returns `api_keys` as `null`. Request the field explicitly when needed, but preserve plaintext tokens at creation because the reference does not establish plaintext recovery through retrieval (L7–15, L38–43, L47–53).

Approved in the independent source review.

## S1049 · Person Tokens

`wiki/stripe-index.md` → `raw/stripe-api-v2-core-person-tokens-2026-12-29.md`

**For “Person Tokens”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference lists account-scoped POST creation and GET retrieval by token ID (lines 9–15). A caller can use a single-use Person Token representing person information to create or update a Person. To create the token, the caller must use a live publishable key in live mode and may use either a secret or a publishable key in a sandbox (line 17). The overview specifies no further caller eligibility or retrieval key rules.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Person Tokens”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the overview described single-use tokens for creating or updating a Person without specifying key types (line 17). On December 29, 2026, it retained that purpose and added a live publishable-key requirement for token creation in live mode and permission to use either secret or publishable keys in a sandbox (line 17). The account-scoped creation and retrieval routes stayed the same (both captures, lines 9–15). The edit clarifies key selection for callers without establishing when Stripe began enforcing or accepting those keys.

Approved in the independent raw coverage review.

## S1059 · Retrieve a person

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-persons-retrieve.md` → `raw/stripe-api-v2-core-persons-retrieve-2026-12-29.md`

**For “Retrieve a person”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents a caller retrieving one associated Person with `GET /v2/core/accounts/{account_id}/persons/{person_id}`. The example uses a bearer secret key and `2026-12-16.endive`, and the operation returns a Person object (lines 5–15, 21–23, 60–62). The Account must be compatible with v2 and Accounts v2 enabled for the merchant. A v1 Account or Customer ID cannot substitute for the v2 Account ID. The non-Connect platform access error directs the caller to use a newer API version or onboard to Connect (lines 68–69, 73–75). For KYC read, the connected account’s country must support sharing KYC data and the account must be able to accept and have accepted the required full service agreement. Each failure has a distinct HTTP 400 error (lines 70–72).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Retrieve a person”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Retrieve a person listed no KYC read errors (lines 64–74). On December 29, 2026, Stripe documented three additional HTTP 400 errors. A platform diagnosing KYC read access can distinguish a connected account that cannot accept the required full service agreement, a country that does not support KYC sharing and an account that has not accepted the agreement (lines 68–75). Both captures retain the same account-scoped retrieval and Person return (lines 7–13, 60–62) and reject v1 Account and Customer IDs (November lines 71–72, December lines 74–75). The request example advances from `2026-10-28.endive` to `2026-12-16.endive` and the response example changes `address.country` from `us` to `US` (both captures, lines 14, 28). The edits do not establish when enforcement began, a new minimum API version or a new country-code validation requirement.

Approved in the independent source review.

## S1085 · Retrieve a Received Credit

`wiki/stripe-index.md` → `raw/stripe-api-v2-money-management-received-credits-retrieve-2026-12-29.md`

**For “Retrieve a Received Credit”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe documents retrieving one Money Management v2 Received Credit by ID. The example shows a caller supplying the credit ID in the URL and a secret key as a bearer credential with Stripe-Version 2026-12-16.endive (lines 7–14). The operation returns a Received Credit object or HTTP 404 with not_found when the resource cannot be found (lines 61–69). The reference specifies no account eligibility or role requirements. The succeeded ACH credit is an example outcome (lines 33–48), not a retrieval prerequisite.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Retrieve a Received Credit”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the request example used 2026-10-28.endive. On December 29, 2026, it used 2026-12-16.endive (line 14 in both captures). November showed amount alone, bank_transfer.origin_type=us_bank_account and network inside bank_transfer.us_bank_account (lines 24–39). December adds amount_received alongside amount, shows bank_transfer.originating_bank_account.type=aba, nests the bank details and a null account_holder_name under aba, and places network=ach at bank_transfer.network (lines 24–46). Readers comparing ACH examples need to follow the revised field paths. Both examples already showed livemode=true (November line 50, December line 57). Retrieval by ID, the returned object and 404 not_found remain unchanged (November lines 7–13 and 54–62, December lines 7–13 and 61–69). The example edits alone establish neither a mandatory migration nor a change in live behavior.

Approved in the independent raw coverage review.

## S1116 · Stripe Treasury reward offer for new Atlas users

`wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-stripe-treasury-offer.md` → `raw/stripe-atlas-stripe-treasury-offer-2026-12-29.md`

**For “Stripe Treasury reward offer for new Atlas users”, which action or information is documented, who can use it and under what conditions?**

Under the December 29, 2026 terms, users who incorporate through Stripe Atlas on or after November 1, 2026 must apply for Stripe Treasury within 7 calendar days of incorporation. Check country availability first. Users can apply before receiving an EIN. Stripe review or business checks can delay approval or opening without affecting the application deadline. If a user applies on time and Stripe determines that the business is ineligible for Treasury, Stripe refunds the Atlas incorporation fee (lines 9–15). Eligible users earn 500 USD or its equivalent in USD-backed stablecoins when the Treasury account opens. Stripe deposits the reward in the financial account’s primary currency within 30 days of meeting the requirements. The Treasury account must be open and the user in good standing both when the requirements are met and on the reward date (lines 17–19). Stripe can disqualify users for misuse, abuse, fraud or gaming and can change or end the offer at any time. Users have no right to funds before distribution and bear applicable taxes (lines 21–23).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Stripe Treasury reward offer for new Atlas users”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 terms give Atlas users 7 calendar days after incorporation to apply for Treasury. The November 7, 2026 terms required them to open the account within that period and on or after November 1, 2026 (November 7, lines 7–11). December applies the November 1 cutoff to Atlas incorporation instead. Users can apply before receiving an EIN, and Stripe review or business checks can push approval or opening past day 7 without invalidating a timely application. December also specifies that Stripe refunds the Atlas incorporation fee if a user applies on time and Stripe determines that the business is ineligible for Treasury (December 29, lines 7–15). A timely application alone does not earn the 500 USD or USD-backed stablecoin reward. Eligible users still earn it upon opening, with deposit within 30 days of meeting the requirements and an open account and good standing required both then and on the reward date (November 7, lines 11–13, December 29, lines 17–19). The captures do not establish live availability or individual approval.

Approved in the independent source review.

## S1124 · Supported endpoints

`wiki/stripe-index.md` → `wiki/concepts/stripe-batch-jobs.md` → `wiki/sources/source-stripe-batch-api-supported-endpoints.md` → `raw/stripe-batch-api-supported-endpoints-2026-12-29.md`

**For “Supported endpoints”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe catalog lets developers preparing Batch Jobs look up supported `/v1` operations by HTTP method and path. All requests in a job must target one endpoint. Use the default maximum of 2 million input lines per job unless the path lists a lower maximum, and split larger workloads into multiple jobs (lines 7–18 and 20–190). For example, invoice creation allows 880,000 lines and invoice payment allows 500,000 (lines 76–78). The catalog does not specify account eligibility, a required API release or the outcome of submitting an oversized job.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Supported endpoints”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s catalog required one endpoint per batch job and listed methods and paths without line limits (lines 7–154). On December 29, 2026, it retains the single-endpoint rule and tells developers to split workloads above the default 2 million input lines per job or the lower maximum shown for the operation (lines 9–18). For example, subscription migration now carries a documented 500,000-line maximum, and the newly listed resume operation has the same maximum (November 7 lines 126–130, December 29 lines 141–146). The expanded list also covers credit note updates and voids, customer tax IDs, invoice creation, PaymentMethods, Radar value list updates, Tax reversals, Issuing card updates and disputes, and quotes (November 7 lines 26–44, 66–76, 99–105 and 132–154, December 29 lines 28–50, 72–90, 113–120 and 148–190). The comparison establishes changes to the catalog. It does not date a service rollout or establish access for a particular account.

Approved in the independent source review.

## S1132 · Customer invoice balance

`wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-customer-balance.md` → `raw/stripe-billing-customer-balance-2026-12-29.md`

**For “Customer invoice balance”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe Billing guide documents how merchants adjust a customer’s invoice balance through the Dashboard or API. A negative adjustment grants credit and a positive adjustment creates a debit. By default, Stripe applies the balance to the next finalized invoice in the matching currency after billing credits and taxes. Credit is capped at the invoice total and the full debit applies. Customers with cash balances must maintain a zero or negative invoice balance. Checkout invoices created with `invoice_creation` enabled are excluded (lines 9–11, 47–48, 63–84, 111–138). To apply existing credit to a specific open invoice, use the Customer Balance Transaction public preview `2026-11-18.preview` on both application and retrieval, with a supporting public-preview SDK if used. No enrollment is required for this feature. Generally available API and Dashboard restrictions remain. From the server, create a transaction with `type=applied_to_invoice`, `applied_to_invoice[invoice]`, `amount` and `currency`. The invoice must belong to the same customer, account and mode, have no pending payment and match the credit currency. Scope connected-account requests to that account. Supply a positive integer in minor units no greater than available credit or the unpaid remainder. Omitting `type` creates an ordinary adjustment. Retrieve the invoice to verify negative applied credit amounts and status. Partial application normally leaves it `open`, full coverage makes it `paid`, and Stripe might settle a remainder below the minimum chargeable amount (lines 140–203). An opposite adjustment cannot unapply credit. Voiding an eligible open invoice restores it (lines 216–225). For a paid-invoice correction, use a credit note to create or link a refund or set `credit_amount` for future invoice credit. Refund the same amount already credited only if an additional benefit is intended. Restoring grant-funded usage requires a separate replacement grant. Verify the refund status and grant availability independently (lines 29–51, 258–294).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Customer invoice balance”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe Billing described invoice adjustments and bank-transfer cash balances without explaining how to divide a correction between a refund, future invoice credit and replacement usage credits (lines 9–27, 29–60, 215–228). On December 29, 2026, it added comparison tables and independent examples showing how merchants should choose and verify each destination (lines 21–51, 247–294). In the example, a 100 USD usage invoice consumed a 40 USD grant and the customer paid 60 USD by card. Correcting half the usage attributes 20 USD to the grant and leaves a 30 USD credit-note total. The merchant can use the credit note to refund 30 USD or credit the invoice balance by 30 USD. Restoring the 20 USD of usage credit requires a separate grant. Refunding the same amount already credited gives an additional benefit and should occur only when intended. Alternatively, voiding the still-open invoice before collection with no pending payment reinstates the original 40 USD grant credits, which expire immediately if the grant has expired. Verify `status=void`, the grant transaction and available balance. The paid invoice cannot be voided (December lines 249–294). December also adds Global Payouts alongside Connect to the Accounts v2 general-availability description. Other Stripe users remain in public preview and preview participants must specify a preview version (both dates line 15). The customer-configured Account cash example changes from `balance_transactions` to `cash_balance_transactions`, distinguishing it from invoice transaction history (November lines 208–221 and December lines 240, 302). Both captures retain automatic application to the next finalized matching-currency invoice as the default. Merchants can also manually apply existing credit through the enrollment-free `2026-11-18.preview` API on both application and retrieval, using a supporting preview SDK if applicable. The invoice must be open for the same customer, account and mode, with matching currency and no pending payment. The positive minor-unit integer cannot exceed available credit or the unpaid remainder. Connected-account requests must be account-scoped. The changed idempotency placeholder leaves the same-key timeout retry rule intact (November lines 31–46, 108–136, 184 and December lines 63–78, 140–168, 216). The edits document guidance and examples without establishing a service rollout or individual account access.

Approved in the independent source review.

## S1175 · Set up a subscription with bank transfers

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-bank-transfers.md` → `raw/stripe-billing-subscriptions-bank-transfer-2026-12-29.md`

**For “Set up a subscription with bank transfers”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows how a business can invoice a customer for a recurring subscription paid by bank transfer. Create a product and recurring price, then associate each subscription with a customer-configured Accounts v2 `Account` or a Customers v1 `Customer` with a valid email address. Transfers fund the customer’s cash balance. For Accounts v2, manage it through the Customers API using the Account ID, as in `/v1/customers/acct_xxxxx/cash_balance`. The Account creation example uses `2026-12-16.preview` (lines 11–47). On the server, pass the price ID and `customer_account` or `customer`, set `collection_method=send_invoice` and configure `days_until_due`. Both examples use 30 days and list `customer_balance` as the payment method type (lines 50–79). Stripe sends an invoice when the subscription is due and marks it paid if the cash balance covers it. Otherwise, the customer receives transfer instructions and a Hosted Invoice Page link. The guide describes automatic or manual reconciliation when funds arrive (lines 81 and 97–101).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Set up a subscription with bank transfers”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For developers managing a customer-configured Accounts v2 Account’s cash balance, the November 7, 2026 guide showed `v1/customers/acct_xxxxx/cash_balances`. The December 29, 2026 guide shows `/v1/customers/acct_xxxxx/cash_balance`. Follow the December example with a leading slash and singular `cash_balance`, retaining the Account ID on the Customers API (both dates, line 21). The Accounts v2 creation example changed its `Stripe-Version` header from `2026-10-28.preview` to `2026-12-16.preview` (both dates, lines 23–36). December adds shell quotes around the `customer_account`, `customer` and `from_subscription` arguments without changing their roles (both dates, lines 62, 74 and 94). Both guides still associate each subscription with a customer, instruct developers to use `send_invoice` and configure `days_until_due`, and show `customer_balance` with a 30-day payment window. Sufficient cash still marks the invoice paid, while insufficient cash prompts transfer instructions (both dates, lines 17–21, 41 and 50–81). The edits do not establish that Stripe retired the earlier path, mandated a preview upgrade or changed eligibility.

Approved in the independent source review.

## S1180 · Build a subscriptions integration (embedded Checkout for web)

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6.md` → `raw/stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6-2026-12-29.md`

**For “Build a subscriptions integration (embedded Checkout for web)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows web developers how to sell fixed-price subscriptions with embedded Checkout. Create a Product and recurring Price for each plan. On the server, create a Checkout Session with the selected Price, `mode=subscription`, `ui_mode=embedded_page` and a `return_url` containing `{CHECKOUT_SESSION_ID}`. Mount Checkout in the browser using the returned `client_secret`. Stripe collects payment details and creates the customer and subscription. Retrieve the Session on return, show the success page for `complete` and remount Checkout for `open`. Check subscription status and Product through lifecycle webhooks, and confirm payment success for delayed methods before granting paid access (lines 35–43, 63–69, 207–228, 268–304, 357–400, 496–504 and 514–520).

Approved in the independent source review.

**What is a consequential limit or exception in “Build a subscriptions integration (embedded Checkout for web)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 embedded web Checkout guide advises developers to avoid placing Checkout inside another iframe because some payment methods redirect customers for confirmation. Load Stripe.js directly from `js.stripe.com`, mount Checkout in a page container and retrieve the Session through your server after the customer returns. An `open` Session indicates a failed or canceled attempt, so remount Checkout for retry. For delayed methods, confirm payment success before granting paid access even if the Session is `complete` or the subscription is `active`. The SEPA test shows a PaymentIntent moving from `processing` to `requires_payment_method` (lines 238–244, 278–280, 357–376, 496–502 and 519–520).

Approved in the independent source review.

## S1184 · Build a subscriptions integration (iOS)

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-build-subscriptions.md` → `raw/stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-12-29.md`

**For “Build a subscriptions integration (iOS)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows iOS developers how to sell fixed-price subscriptions using native PaymentSheet and server endpoints. For digital goods or services consumed in the app, Stripe says developers generally must use Apple’s in-app purchase APIs, with exceptions including one-to-one personal services and apps based in specific regions. The guide states iOS 13 or later but names no specific SDK release or eligible storefront (lines 21–60). Create a Product and recurring Price per tier and a Customer on the server. Product `tax_code` is required for Managed Payments and optional otherwise. If the business collects sales tax, VAT or GST, set `automatic_tax[enabled]=true` when creating the Subscription. Confirm whether this applies before skipping it. Without active registration in the customer’s jurisdiction, Stripe calculates zero tax (lines 122–169 and 252–313). The app sends the Customer and Price IDs. The server uses `payment_behavior=default_incomplete` and returns the expanded first invoice’s `confirmation_secret.client_secret`, Customer ID, ephemeral key secret and Subscription ID. Flexible billing requires API `2025-06-30.basil` or later. The key example pins that exact version. The response shows `incomplete` despite the prose saying `inactive` (lines 319–358 and 767–811). PaymentSheet confirms the first PaymentIntent and handles required authentication. For redirects, use a custom URL scheme and `returnURL` and forward callbacks to the SDK. Universal Links are excluded for this flow (lines 824–935). Verify webhook signatures, record `invoice.paid` and check Subscription status and Product for access. With delayed methods, neither sheet completion nor `active` alone proves payment success. Wait for success before fulfillment. Notify customers of payment failure and revoke access on deletion, avoiding duplicate API cancellation work. A canceled Subscription requires a new Subscription on the existing Customer after updating billing details and the default payment method (lines 861, 1049–1116, 1133–1143 and 1185–1189). Disclose Stripe’s interaction-data use and obtain necessary rights and consents (lines 1433–1435).

PASS · Question one passes. December lines 21–60, 122–169, 252–358, 767–811 and 824–935 support the developer scope, Apple restrictions, conditional tax setup, server creation, version qualifications and native confirmation flow. Lines 861, 1049–1116, 1133–1143, 1185–1189 and 1433–1435 support delayed-payment safeguards, verified webhook handling, cancellation and disclosure.

**What changed from November 7 to December 29 in “Build a subscriptions integration (iOS)”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the iOS plan-change request sent `priceId` while the server expected `newPriceId`. On December 29, 2026, the app sends `newPriceId`, resolving that mismatch. The separate Accounts v2 invoice preview switches to `client.v1` calls but still expects `customerAccountId` for `customer_account`. The app’s `customerId` matches the Customers v1 preview (November lines 1309–1338 and 1359–1425, December lines 1222–1251 and 1272–1338). November omitted tax setup. December makes Product `tax_code` required for Managed Payments and optional otherwise, and directs businesses collecting sales tax, VAT or GST to enable `automatic_tax[enabled]=true` on Subscription creation. Confirm applicability before omitting it. Without active registration in the customer’s jurisdiction, calculated tax is zero. The unchanged sample request omits the setting and its response shows tax disabled, so the edit establishes no new default (November lines 253–269 and 404–457, December lines 150–170, 305–313 and 345–368). Both versions instruct developers to verify webhook signatures. December removes November’s unsigned Ruby branch and explicitly maps paid invoices to provisioning and status storage, failed payments to customer notification and new card details, and subscription deletion to access revocation. A populated `request.id` identifies your API cancellation, so skip work already done. A null value indicates automatic cancellation under your settings. The Ruby branches remain placeholders. December’s local forwarding example adds `--all-snapshot` and requires Stripe CLI `v1.51.0` or later (November lines 1136–1217, December lines 1049–1129). December changes Apple’s in-app purchase wording from “must” to “generally must” for digital goods or services consumed in-app and retains the examples of one-to-one personal services and apps based in specific regions. It establishes no new eligibility. Both captures retain first-invoice confirmation, the `2025-06-30.basil` minimum for flexible billing and the requirement to wait for delayed payment success before fulfillment (November lines 27, 426–443 and 948–954, December lines 46–48, 337–354 and 861–867).

PASS · Question two passes. November lines 27, 253–269, 404–457, 948–954, 1136–1217 and 1309–1425 compared with December lines 46–48, 150–170, 305–368, 861–867, 1049–1129 and 1222–1338 establish the wording, tax, webhook, CLI and example changes. The answer correctly separates the repaired plan update from the remaining Accounts v2 preview mismatch and preserves the unchanged payment conditions.

## S1185 · Build a subscriptions integration (React Native)

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-build-subscriptions.md` → `raw/stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-12-29.md`

**For “Build a subscriptions integration (React Native)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows React Native developers how to collect fixed-price subscription payments with a native PaymentSheet and server endpoints. On iOS, developers generally must use Apple’s in-app purchase APIs for digital products or services consumed in the app, with exceptions including one-to-one personal services and apps based in specific regions. The guide pins no React Native SDK release. Initialize with a publishable key and install native iOS dependencies with `pod install` (lines 21–75). Create a Product and recurring Price for each tier. Product `tax_code` is required for Managed Payments and optional otherwise. Confirm whether the business collects sales tax, VAT or GST and, if so, enable `automatic_tax[enabled]=true` when creating the Subscription. Without active registration in the customer’s jurisdiction, calculated tax is zero (lines 124–171 and 335–343). The server creates a Customer and uses its ID and the chosen Price with `payment_behavior=default_incomplete`. Return `latest_invoice.confirmation_secret.client_secret`, the Subscription ID, Customer ID and ephemeral key secret. Flexible billing requires API `2025-06-30.basil` or later. The ephemeral-key example pins that version separately (lines 315–332, 345–390 and 812–853). PaymentSheet confirms the first PaymentIntent and handles required authentication. On iOS, methods requiring a return URL remain hidden without one. Configure a custom scheme, set `returnURL` and forward callbacks to `handleURLCallback` (lines 866–926 and 928–996). Verify webhook signatures, store paid invoice status and check Subscription status and Product for access. With delayed methods, sheet completion or `active` status alone cannot establish payment success. Wait for verified success before fulfillment. Request new card details after payment failure and revoke access on deletion. A canceled Subscription requires a new subscription on the existing Customer after updating billing details and the default payment method (lines 920, 1112–1126, 1196–1206 and 1257–1261).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Build a subscriptions integration (React Native)”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, React Native developers enabling optional recurring Apple Pay saw `cardItems` in the instructions and `cartItems` in code. On December 29, 2026, the instructions match the example. Use `cartItems` with a recurring summary item for the intended charge and set `merchantCountryCode` to the business country. Merchant tokens remain optional. December adds `merchantDisplayName` to the sheet example without establishing a new SDK requirement (November lines 967–973, 1117–1121 and 1142–1148, December lines 878–885, 1029–1033 and 1054–1060). Separately, November 7 said developers must use Apple’s in-app purchase APIs for digital products or services consumed within the app. December 29 explicitly scopes that instruction to iOS and says developers generally must use those APIs for those purchases. Both dates give one-to-one personal services and apps based in specific regions as examples of exceptions. The wording change establishes no new app eligibility (November line 27, December lines 46–48). December adds Product `tax_code` guidance, required for Managed Payments and optional otherwise, and directs businesses collecting sales tax, VAT or GST to enable `automatic_tax[enabled]=true` on Subscription creation. Confirm that condition before skipping the step. Without active registration in the customer’s jurisdiction the calculation returns zero. November omitted these instructions and both create examples show tax disabled (November lines 255–271 and 463–496, December lines 152–172, 335–343 and 383–406). Both guides require webhook signature verification. December removes the unsigned Ruby branch and documents actions for paid invoices, failed payments and deletions. A set `request.id` on `customer.subscription.deleted` identifies your API cancellation, so skip work already done. A null value indicates automatic cancellation under your settings. Developers still implement those actions. The local forwarding example now uses `--all-snapshot` with Stripe CLI `v1.51.0` or later (November lines 1200–1282, December lines 1112–1194). December changes Accounts v2 invoice preview calls to `client.v1`, but the app still omits both customer identifiers expected by the respective server examples. The separate plan update already used matching `newPriceId` fields (November lines 1373–1521, December lines 1285–1433). December removes the entitlement walkthrough without establishing changed entitlement timing. Both dates retain first-invoice confirmation, API `2025-06-30.basil` or later for flexible billing and the requirement to wait for delayed payment success before fulfillment (November lines 24–150, 463–479 and 1008–1014, December lines 24–48, 374–390 and 920–926).

Approved in the independent source review.

## S1193 · Set up payment methods for subscriptions with no initial payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-subscriptions-setup-intents.md` → `raw/stripe-billing-subscriptions-deferred-payment-2026-12-29.md`

**For “Set up payment methods for subscriptions with no initial payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide covers integrations creating subscriptions that require no initial payment. Free trials, usage-based billing, coupons and applied customer invoice balances can produce this situation. Stripe automatically creates a SetupIntent to collect payment details and authenticate and authorize the customer’s card without charging it. This can improve the chances of a successful first non-zero off-session payment (lines 7–25). If both checks succeed or are unnecessary, `subscription.pending_setup_intent` is `null` and no action is needed. Otherwise Stripe recommends resolving the failure while the customer is on-session. For `requires_action`, call `stripe.confirmCardSetup` on the front end with the client secret so the customer can authenticate. The field clears after any required authorization succeeds or if authorization is unnecessary (lines 25 and 31–56). For `requires_payment_method`, collect a replacement and update the Customer’s or Subscription’s default payment method (lines 58–63). A pending SetupIntent does not cancel automatically when the subscription ends. Listen for `customer.subscription.deleted` and cancel it manually if needed (line 27).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Set up payment methods for subscriptions with no initial payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide listed applied customer credit balances as one reason a subscription might require no immediate payment (line 9). On December 29, 2026, it added that a customer credit balance is also called a customer invoice balance and records invoice adjustments, distinct from billing credit grants (line 9). Integrators should read the example as referring to invoice adjustments. The edit establishes no new eligibility rule or change in payment behavior. Both guides say Stripe automatically creates a SetupIntent when no initial payment is required, recommend resolving failed checks while the customer is on-session and direct integrations to cancel a pending SetupIntent manually only if needed after `customer.subscription.deleted` (November 7 and December 29, lines 25–27). The client-side recovery steps and examples are unchanged (both dates, lines 31–83).

Approved in the independent source review.

## S1248 · Configure trial offers on subscriptions

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-trial-offers.md` → `wiki/sources/source-stripe-subscriptions-trial-offers.md` → `raw/stripe-billing-subscriptions-trials-2026-12-29.md`

**For “Configure trial offers on subscriptions”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide explains how to give a recurring subscription item a temporary free or paid Price through the Dashboard or Subscriptions API. Use flexible billing, upgrading existing classic subscriptions, and send `2026-09-30.endive` or later in general API requests. Only invited accounts can use flexible-billing Stripe-hosted Checkout in private preview. Other Checkout Sessions integrations, Pricing Tables, Payment Links and Elements with Checkout Sessions are excluded. Offers cannot be combined with legacy `trial_end` (lines 10–26 and 36–51). Configure two recurring Prices and a duration, then attach the offer ID through `items.current_trial.trial_offer`. The post-trial Price must differ from all Prices already on the subscription. You cannot change trial length after subscription creation or schedule extensions or reductions (lines 28–34, 59–61, 89–104 and 135–159). A paid trial requires immediate successful payment. Only subscriptions containing exclusively zero-priced offers are `trialing` (lines 376–381). At expiry Stripe removes the offer and switches the item to its post-trial Price. To remove only that item, use an API-only public preview timestamp schedule and omit it from the next phase while keeping the other items. The examples use `2026-03-25.preview`. To cancel the whole subscription at paid-trial end, set `cancel_at` to that date (lines 62–63, 244–283 and 295–340). Customers can view and cancel subscriptions in the portal and reactivate those scheduled to cancel. While an offer is active they cannot update, pause or resume the subscription there (line 55). At each offer’s end, a missing payment method defaults to invoice creation, with `past_due` if the invoice cannot be paid. You can instead configure cancellation or pause. Prebilling beyond trial end overrides those settings, and trials without a payment method exclude metered items (lines 436–448).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Configure trial offers on subscriptions”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 said Stripe removes an expired offer and described no native way to schedule deletion of one item. December 29, 2026 explicitly says the item continues at its configured Price and removing the offer does not cancel the subscription. It now tells integrators to start a schedule phase that omits the unwanted item and retains the others (November lines 48–52, December lines 59–63). Both captures restrict schedule offers to the API-only timestamp public preview, illustrated with `2026-03-25.preview`. The new instructions clarify how to use that route and do not establish a new rollout (November lines 43 and 241–280, December lines 51 and 244–283). November described portal viewing and cancellation in terms of offers and broadly allowed reactivation. December identifies subscriptions as the objects customers view and cancel, specifies reactivation for subscriptions scheduled to cancel and ties the portal update, pause and resume restrictions to an active offer (November line 44, December lines 53–55). Both November anchor examples sent `unchanged` despite describing a full unprorated period. Both December requests send `now`, matching the existing default. `unchanged` still preserves the anchor and prorates the intervening period (November lines 400–431, December lines 403–434). December also defines a discounted trial as paid above zero and below the regular price without requiring a coupon, separates out zero-priced free trials and highlights the existing Dashboard route (November lines 10–21 and 63–82, December lines 10–21 and 66–85). General integration still requires flexible billing and `2026-09-30.endive` or later, excludes legacy `trial_end` and limits Checkout to invited flexible-billing Stripe-hosted private preview accounts (November lines 23–39, December lines 23–26 and 36–47).

Approved in the independent source review.

## S1265 · Set up billing credits

`wiki/stripe-index.md` → `raw/stripe-billing-subscriptions-usage-based-billing-credits-implementation-guide-2026-12-29.md`

**For “Set up billing credits”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide documents how a business using Stripe Meters can offer customers prepaid or promotional usage credits. First create a billing meter, add it to a pricing model and create a subscription containing the customer, product and usage-based price. Create the customer's grant through the Dashboard or API. Credits apply only to subscription line items linked to a meter price. The Usage Records API is unsupported (lines 9–23). The Dashboard allows optional price eligibility, and the API example for a specific metered item uses billable_items with a preview-version parameter link (lines 25–65). After invoice finalization, Stripe automatically applies eligible credits and updates the grant's available balance. The business can inspect invoice credits in the Dashboard and retrieve balances and transactions through the Dashboard or API (lines 67–113). For optional funding, the business can collect payment through a one-off invoice. The API flow calls for listening for invoice.paid before granting credits (lines 115–149).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Set up billing credits”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 9 described offering customers credits when they prepay for usage-based products or services or as a promotion. On December 29, 2026, line 9 condensed this to prepaid or promotional usage credit through credit grants. Both captures already instructed readers to create grants through the Dashboard or API (line 21). December added api-version=2024-12-18.acacia to the previously unversioned Usage Records API link while retaining the same exclusion (line 23 in both captures). December also quoted previously unquoted customer, credit_grant and invoice arguments in the cURL examples (lines 44, 58, 91, 111–112, 130, 138 and 142 in both captures). These edits establish no new API version requirement or change in eligibility, grant scoping, invoice application or the optional invoice.paid funding flow. Both dates retain the preview-linked billable_items example and the same operational instructions (lines 13–23, 53–69 and 115–149).

Approved in the independent raw coverage review.

## S1271 · Create and configure a meter

`wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-meters-configure.md` → `raw/stripe-billing-subscriptions-usage-based-meters-configure-2026-12-29.md`

**For “Create and configure a meter”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells businesses using Stripe Billing Meters to create and configure a meter in the Dashboard or through the API before recording customer usage. The meter aggregates events over a billing period and attaches to prices. Choose Sum, Count or Last before completing configuration because only the display name can change afterward. Send usage with the matching `event_name`, which can belong to only one meter (lines 9–30 and 49–51). To correct Count usage, cancel the incorrect current-period event through a Meter Event Adjustment using its `identifier` within 24 hours of sending it to Stripe. A negative quantity won’t reduce the count. For Sum, negative quantities can offset usage, and Stripe reports zero invoice line item usage if overall cycle usage is negative. The guide gives no equivalent negative-quantity instruction for Last. Cancellation won’t update or replace a finalized invoice, and Stripe doesn’t support billing adjustments for canceled usage on a finalized invoice sent to a customer (lines 56–69).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create and configure a meter”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described negative quantities as a way to correct usage without naming an aggregation formula and said it reports zero invoice line item usage when overall cycle usage is negative (line 70). On December 29, 2026, Stripe expressly applies that guidance to Sum and directs users of Count meters to cancel incorrect events through a Meter Event Adjustment because a negative quantity doesn’t reduce the count (lines 60–62). Both guides address incorrect events in the current billing period, require the event’s `identifier` and limit cancellation to events sent to Stripe within the last 24 hours. Stripe won’t update or issue a corrected finalized invoice and doesn’t support billing adjustments for canceled usage on a finalized invoice sent to a customer (November 7 lines 66–68, December 29 lines 56–58). The revised guidance leaves negative-quantity corrections for Last unspecified and doesn’t establish when or whether Stripe changed runtime behavior.

Approved in the independent source review.

## S1278 · Monitor usage with alerts

`wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-monitor-usage-alerts.md` → `raw/stripe-billing-subscriptions-usage-based-monitor-2026-12-29.md`

**For “Monitor usage with alerts”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe guide says you can configure meter usage alerts through the Dashboard or API for specific customers or all customers. Stripe notifies you when a customer exceeds the usage threshold. Stripe evaluates the alert when you report usage after creating it, including previously reported usage in that evaluation. Creation alone does not establish immediate evaluation. The limit is 25 alerts per meter and customer combination (lines 7–9, 33–36 and 49). You can enter your email address to request preview access to spend and low-credit-balance alerts. Requesting access does not establish account access (lines 11–22). Billing thresholds trigger invoices and do not apply to trials or support per-package tiered pricing. Stripe skips evaluation during the final 24 hours before a subscription ends. Each subscription can have one monetary threshold above the sum of flat rates on usage-based subscription items, and each subscription item can have one usage threshold. Stripe excludes taxes and includes discounts and billing credits from credit grants in the monetary check. Invoiced amounts or usage may slightly exceed the threshold because issuance can lag (lines 9 and 38–47).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Monitor usage with alerts”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 guide explicitly identifies credit grants as the source of billing credits Stripe includes when checking a monetary threshold. November 7, 2026 referred simply to billing credits. Both include discounts and exclude taxes (November 7 line 43, December 29 line 43). November 7 described per-package tiered pricing as currently unsupported within the billing threshold limitations. December 29 explicitly says billing thresholds do not support it (lines 38 and 47 on both dates). These clarifications do not establish a new calculation or a change in pricing support. Both guides allow one monetary threshold per subscription above the sum of flat rates on usage-based subscription items and one usage threshold per subscription item (lines 42 and 44–45 on both dates). Both also say Stripe evaluates usage alerts when you report usage after creation and counts earlier reports. The older wiki summary omitted that trigger, but it was already documented on November 7 (line 35 on both dates).

Approved in the independent source review.

## S1283 · Set up thresholds

`wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-thresholds-setup.md` → `raw/stripe-billing-subscriptions-usage-based-thresholds-2026-12-29.md`

**For “Set up thresholds”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells businesses billing customers for metered subscriptions to report usage before Stripe creates a threshold invoice. If a meter event arrives afterward and its timestamp falls within the covered interval, Stripe excludes it from that invoice and all later invoices, even if the anchor stays unchanged. The finalization grace period gives no extra reporting time (lines 13–19). Businesses can set a subscription spending threshold through the Dashboard or API using a positive integer of at least 50 in the smallest currency unit, in multiples of the product’s unit cost (lines 21–34). For a subscription item’s usage threshold, use the API. Stripe recommends more than one unit to avoid frequent invoices and does not support this setting in the Dashboard (lines 36–44). The anchor normally stays unchanged and tiers reset at period end. Set `billing_thresholds[reset_billing_cycle_anchor]=true` to reset both at the threshold (lines 46–60 and 71).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Set up thresholds”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said threshold invoices exclude usage reported during the finalization grace period and cover usage only up to invoice creation (line 17). On December 29, 2026, Stripe retained that cutoff and clarified that if you report a meter event after Stripe creates a threshold invoice and its timestamp falls within the interval covered, Stripe excludes the usage from that invoice and every later invoice, even if the billing cycle anchor stays unchanged (lines 17–19). Report those events before invoice creation because they will not carry forward. The default unchanged anchor and the requirement to enable anchor reset to reset tiers at the threshold remained the same (November lines 46–53, 58 and 69, December lines 48–55, 60 and 71). The subscription item example changed the ID placeholder’s spelling while retaining the same endpoint and example `usage_gte` value of 2000 (November lines 39–41, December lines 41–43). These edits establish clearer reporting guidance without dating a service change or introducing a new API requirement.

Approved in the independent source review.

## S1292 · Usage-based billing

`wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-usage-based.md` → `raw/stripe-billing-usage-based-2026-12-29.md`

**For “Usage-based billing”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 overview directs businesses to use Metronome to meter product or service usage, define pricing and automate invoices (lines 7–11). Developers can use their Stripe secret key to call the Metronome API. The overview also links to a quickstart for obtaining a token and making a first request (lines 19–23). It does not specify account eligibility for secret key use. The migration guide applies to businesses with an existing usage-based billing integration that want to move to Metronome (line 27).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Usage-based billing”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe linked to a token quickstart without mentioning Stripe secret key use in this overview (lines 15–21). On December 29, 2026, it explicitly directed developers to guidance on calling the Metronome API with their Stripe secret key while retaining the token quickstart (lines 19–23). It also revised the integration guide description and added dedicated setup and invoice and payment references (November 7, line 15 and December 29, lines 15–21). Developers can now find both credential routes from the overview. The edit establishes neither a rollout date nor account eligibility and does not require developers to replace tokens.

Approved in the independent source review.

## S2526 · Embed a checkout page in your site

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-quickstart.md` → `raw/stripe-checkout-embedded-quickstart-2026-12-29.md`

**For “Embed a checkout page in your site”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows merchants how to let customers pay through a full Checkout page embedded on their website. The merchant’s server creates a Checkout Session with `ui_mode=embedded_page` using a secret or restricted API key and returns the Session’s `client_secret` for browser mounting. Keep prices and availability on the server, use predefined Price IDs and choose `payment` for one-time payments, `subscription` for recurring payments or `setup` for future payment setup (lines 9, 173–199). Initialize Stripe.js with a publishable key, load it directly from `js.stripe.com` without bundling or self-hosting it and avoid nesting Checkout in another iframe because some methods require redirects (lines 201–241). For the illustrated redirect flow, the merchant hosts the `return_url` with `{CHECKOUT_SESSION_ID}`. Stripe substitutes the ID before redirecting. Retrieve Session status server-side, remount for `open` and show a success page for `complete`. Fulfill orders through a webhook after payment succeeds (lines 185–189, 243–268, 1340–1342). The optional local webhook forwarding example requires Stripe CLI v1.51.0 or later and uses `--all-snapshot` (lines 1310–1316).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Embed a checkout page in your site”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For developers testing embedded Checkout webhooks locally, the November 7, 2026 example used `stripe listen --forward-to localhost:3000/api/webhooks` with no stated CLI minimum (lines 1294–1297). The December 29, 2026 example requires Stripe CLI v1.51.0 or later for that optional step and adds `--all-snapshot` to forward snapshot events to the same destination (lines 1310–1316). The application startup command still obtains the signing secret with `stripe listen --print-secret` (November line 1301, December line 1320). December also adds Dashboard key lookup instructions, changes the future-payment setup link and revises the Stripe.js description without changing the direct-loading rule (November lines 11–155, 183, 199, December lines 11–171, 199, 215). Selected Node, Python and Go examples move from 23.0.0, 16.0.0 and v87.0.0 to 23.4.0, 17.2.0 and v87.3.0 respectively. The Go sample revises shipping, automatic-tax and mode parameters (November lines 390, 403, 516, 636–650, 678, December lines 406, 419, 532, 652–666, 694). One React project switches from `^8.202.0` and Yarn to `^23.4.0` and npm, while another retains the earlier choices (November lines 809, 822, 961, 974, December lines 825, 838, 977, 990). These edits do not establish a universal SDK upgrade requirement or a service rollout. Merchants still create embedded Sessions server-side, use Session status for the return view and fulfill through a webhook after payment succeeds (November lines 157–183, 243–252, 1323, December lines 173–199, 259–268, 1342).

Approved in the independent source review.

## S2532 · Additional commands

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-additional-commands.md` → `raw/stripe-cli-additional-commands-2026-12-29.md`

**For “Additional commands”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells Stripe CLI users to run `stripe open <shortcut>` to open documentation or the Dashboard in a browser and `stripe open --list` to list shortcuts. Dashboard shortcuts default to `/test/` URLs and ignore the CLI’s selected sandbox. Select the intended sandbox in the Dashboard to use its data, or pass `--live` to open live mode (lines 42–54, 131–156). `stripe version` reports the CLI version and checks for updates. With the recommended installation method, the CLI automatically installs patch or minor updates by default as you use it. Set `STRIPE_NO_AUTO_UPDATE` to opt out. Automatic upgrades might be inactive for alternate installations, so consult the CLI readme for platform-specific options (lines 9–34). The guide says `stripe terminal quickstart` is no longer included and supported only the deprecated Verifone P400. It directs Terminal developers to Connect to a reader for simulated-reader testing (lines 36–40).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Additional commands”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described `stripe open` as defaulting to a sandbox and offered `--live`. On December 29, 2026, Stripe retained `--live` and clarified that Dashboard shortcuts default to `/test/` URLs independently of the CLI’s selected sandbox. Users must select the intended sandbox in the Dashboard to work with its data. This clarifies the instructions without establishing when runtime behavior changed (November lines 100–104, 192–193, December lines 44–48, 136–137).

December replaces the documented `dashboard/` shortcut suffixes `connect/collected`, `products`, `tax` and `terminal/hardware/orders` with `connect/collected-fees`, `subscriptions/products`, `tax-rates` and `terminal/hardware_orders`, respectively. Products now points to `/test/subscriptions/products` instead of `/test/products`, and settings points to `/test/settings` instead of `/settings`. The other three destinations are unchanged. The revised list does not establish whether older names still work in a particular installation (November lines 130–131, 164–175, December lines 74–75, 108–119).

November documented `stripe terminal quickstart` for the Verifone P400 with `--api-key` as its only supported flag. December says the command is no longer included, identifies the P400 as deprecated and directs developers to simulated-reader testing. Feedback and help sections disappeared without a comparable removal statement (November lines 9–77, December lines 9–42). Both captures document `stripe version` for version and update checks. December adds that recommended installations automatically install patch or minor updates by default during use, with `STRIPE_NO_AUTO_UPDATE` as the opt-out. Alternate installations might need platform-specific update steps. The example version `1.3.0` remains illustrative (November lines 79–97, December lines 9–34).

Approved in the independent source review.

## S2533 · agent setup

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-agent-setup.md` → `raw/stripe-cli-agent-setup-2026-12-29.md`

**For “agent setup”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference describes how developers using the Stripe CLI can run `stripe agent setup` to detect AI coding clients and install the relevant Stripe plugin, skills and MCP server. Use `--client` to target `claude-code`, `codex`, `cursor`, `grok`, `kiro` or `openclaw` (lines 5–28). The example shows interactive setup. `-y` or `--yes` skips prompts and configures all detected clients, while `--force` reinstalls existing tooling. `--status` shows installed tooling and `--json` reports status and planned actions without making changes (lines 30–48).

Approved in the independent source review.

**What changed from November 7 to December 29 in “agent setup”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the `stripe agent setup` reference listed only `claude-code`, `codex` and `cursor` for `--client`. Developers could use `--skills` to install skills directly without a prompt and `--skills-scope` to choose `local` for the current directory by default or `global` for the home directory (lines 9–16, 24–28). On December 29, 2026, the reference also lists `grok`, `kiro` and `openclaw` as individual targets and no longer documents either skills flag or a scope default (lines 9–40). Both captures describe skills installation and a `--json` preview that makes no changes (November lines 7, 21–22, December lines 7, 33–34). The edits do not establish a rollout date, removal of the flags from the CLI or a change in the installation default.

Approved in the independent source review.

## S2534 · Authenticate with API keys

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-api-keys.md` → `raw/stripe-cli-api-keys-2026-12-29.md`

**For “Authenticate with API keys”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide directs Stripe CLI users obtaining a regular sandbox secret key to select the intended sandbox in the Dashboard and copy its `sk_test_` secret key from the API keys page (line 16). Stripe recommends `login` for automatic session refresh and secure operating-system credential storage when available (line 7). Users can enter a key interactively, save it for subsequent commands or use `--api-key` to override local configuration for one command. Environment variables take precedence over all other credentials and configuration settings. `STRIPE_API_KEY` supplies the key and `STRIPE_DEVICE_NAME` sets the device name shown in Dashboard logs (lines 9–14, 18–21). Separately, logged-out users who run `stripe sandbox create` without credentials receive temporary credentials in their CLI profile that work before login or claiming. These expire after seven days unless claimed. The temporary key allows 1,000 requests per key per fixed three-day window and 50 requests per second per key. After claiming, replace it with a regular sandbox API key for regular rate limits (December 29, 2026 sandbox guide, lines 18–28).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Authenticate with API keys”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe illustrated persistent CLI configuration with `stripe config --set test_mode_api_key sk_test_123` without explaining sandbox selection (lines 9–26). On December 29, 2026, the guide omits that example and tells users how to find the regular `sk_test_` secret key for a particular sandbox by selecting it in the Dashboard before copying the key from the API keys page (lines 12–16). This guidance applies to regular Dashboard keys. The December 29 sandbox guide separately allows logged-out users creating a claimable sandbox without credentials to use temporary credentials before login or claiming. Those credentials expire after seven days unless claimed. After claiming, replace the temporary key with a regular sandbox API key for regular rate limits (sandbox guide, lines 18–28). Both API-key captures recommend login, retain interactive entry and persistent configuration, describe `--api-key` as a one-command override of local configuration and give environment variables precedence (November lines 7–26, December lines 7–21). December specifies that the device name appears in Dashboard logs (November line 26, December line 21). The edit establishes no removal of the configuration command, change in credential precedence or CLI defaults, or required prefix for temporary credentials.

Approved in the independent source review.

## S2535 · completion

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-completion.md` → `raw/stripe-cli-completion-2026-12-29.md`

**For “completion”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells Stripe CLI users running Bash, fish or zsh on macOS or Linux to run `stripe completion`. The CLI creates a shell completion script and prints instructions for the user to add it to their profile. Windows is unsupported (lines 7–11). Users can select `bash`, `fish` or `zsh` with the optional `--shell` flag. Without it, the CLI attempts to detect the platform automatically (lines 15–22).

Approved in the independent source review.

**What changed from November 7 to December 29 in “completion”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 guide adds fish to the documented shell choices, so fish users on macOS or Linux can explicitly select `--shell fish`. It explains that `stripe completion` generates a script and prints instructions for the user to add it to their profile (lines 7–11, 15–22). The November 7, 2026 guide listed only Bash and ZSH and described displaying platform-specific and shell-specific instructions (lines 7–13, 19–24). Both retain macOS and Linux support, exclude Windows and describe automatic platform detection when `--shell` is omitted (November lines 7–13, 19–24, December lines 7–9, 15–22). The wording does not establish when fish support or script generation first shipped.

Approved in the independent source review.

## S2542 · events resend

`wiki/stripe-index.md` → `raw/stripe-cli-events-resend-2026-12-29.md`

**For “events resend”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference directs CLI users to run `stripe events resend <event_id>` with the ID of an event created within the last 30 days. The local webhook endpoint forwards the event to any running `stripe listen` session. Use `--webhook-endpoint=<endpoint_id>` for a specific destination (lines 7–16, 47–48). For a connected account's event, pass the connected account ID with `--account`. Without an explicit destination, a running listener receives the event through the local Connect endpoint as a Connect event. For an explicit destination, choose a platform Connect endpoint subscribed to that event type. Do not use `--stripe-account` with this command. It sends the request as the connected account and causes a webhook configuration error (lines 9, 20–21, 47–48). Requests default to a sandbox. `--live` selects a live request (lines 35–36).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “events resend”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 documented the local default, `--webhook-endpoint` for a specific destination and a 30-day limit. It already directed users to supply the connected account ID with `--account` for platform Connect resends and excluded `--stripe-account` with Connect (lines 7, 18–19, 45–46). December 29, 2026 retains those instructions and explains that the local endpoint forwards events to running `stripe listen` sessions. For a connected account's event, omitting `--webhook-endpoint` routes it through the local Connect endpoint as a Connect event. An explicit destination must be a platform Connect endpoint listening for that event type. The guide explains that `--stripe-account` sends the request as the connected account and causes a webhook configuration error (lines 7–9, 20–21, 47–48). The added `--account` example illustrates the local route (lines 58–62). These edits clarify destination selection and error avoidance without establishing a change in CLI implementation or successful delivery.

Approved in the independent raw coverage review.

## S2543 · feedback

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-feedback.md` → `raw/stripe-cli-feedback-2026-12-29.md`

**For “feedback”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide describes humans and agents using `stripe feedback` with a CLI login or API key to submit feedback about any part of Stripe. The optional `--actor` defaults to `agent` for recognized coding agents and `human` otherwise (lines 7, 13, 26–30). Supply `--sentiment` as `positive`, `negative`, or `neutral`, plus `--message` and `--context` of 10 to 2,000 characters each. Context explains what you were trying to do (lines 17–24). Interactive terminals prompt for missing values. Non-interactive runs and `--json` require all three flags. `--json` disables prompts and prints JSON (lines 9, 32–33). The example shows a recorded feedback ID. Stripe cannot reply through this channel and directs account or integration questions to Stripe Support (lines 11, 39–47).

Approved in the independent source review.

**What changed from November 7 to December 29 in “feedback”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, `stripe feedback` printed GitHub issue and feature feedback form links for CLI users (lines 7–26). On December 29, 2026, the command name remained the same, but the guide describes humans or agents submitting feedback about any Stripe product directly with a CLI login or API key (lines 7–13, 26–30). Interactive users can answer prompts. Scripts running non-interactively and users selecting `--json` must pass `--sentiment` (`positive`, `negative`, or `neutral`), `--message` and `--context`, with 10 to 2,000 characters each for the latter two (lines 9, 17–24, 32–33). The December example shows a recorded feedback ID, which does not imply a reply. Stripe cannot respond here and directs account or integration help to Stripe Support (lines 11, 39–47). The captures establish no release cutoff, live rollout or closure of the previous channels.

Approved in the independent source review.

## S2545 · Global Flags

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-flags.md` → `raw/stripe-cli-flags-2026-12-29.md`

**For “Global Flags”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells Stripe CLI users to pass JSON service configuration to `--config` for `stripe provision`, an alias for `stripe projects add`. Otherwise `--config` selects a CLI configuration file, defaulting to `$HOME/.config/stripe/config.toml` (lines 25–28). Users can select the account associated with a supplied secret key using `--api-key`, choose a named project configuration with `--project-name`, control color and logging, run a command on behalf of another device or inspect command help (lines 13–23, 30–50). Logging defaults to `info`, with `trace` for maximum detail and `error` for errors alone (lines 36–47). Global flags generally combine with command-specific flags and arguments, but `--version` is intended to run alone to print the CLI version (lines 7–9, 52–53).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Global Flags”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe CLI guide described flags for every command and gave only a file path for `--config`. On December 29, 2026, it explained that global flags generally combine with command-specific flags and arguments and explicitly told users of `stripe provision`, an alias for `stripe projects add`, to supply service configuration as JSON instead of a file path (November lines 7, 25–26, December lines 7, 25–28). November said `error` showed every log including errors. December says `error` shows only errors and lists `trace` for more detail than `debug`. Both retain `info` as the default and advise running `--version` alone (November lines 34–43, 48–49, December lines 36–47, 52–53). These edits clarify which input and log level to choose without establishing when an installed CLI version began supporting those behaviors.

Approved in the independent source review.

## S2547 · help

`wiki/stripe-index.md` → `raw/stripe-cli-help-2026-12-29.md`

**For “help”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide documents how Stripe CLI users can inspect any command's help using `stripe help` followed by the command path, as in `stripe help login`, or by adding `-h` or `--help` to the command (lines 7–18). The guide specifies no account role, authentication prerequisite or CLI version for viewing help.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “help”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the introduction gave `stripe help [path to command]` and the following note documented both help flags (lines 7–11). On December 29, 2026, the introduction highlights `--help` and `-h`, retains the note and still shows `stripe help login` (lines 7–18). November's login example showed `stripe login [flags]` and the help flag (lines 22–29). December's expanded example also shows `stripe login [command]` and `--complete string` for polling a URL from `stripe login --non-interactive` to complete browser login (lines 22–34). The example makes that option easier to discover. It establishes neither a new login requirement nor when the option became available.

Approved in the independent raw coverage review.

## S2548 · Install the Stripe CLI

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-install.md` → `raw/stripe-cli-install-2026-12-29.md`

**For “Install the Stripe CLI”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide directs users installing the Stripe CLI to paste the script for their operating system into a terminal shell and start a new terminal session once installation completes. The CLI applies updates automatically with this method. Users who installed another way must update manually (lines 7–9). Account login, agent tooling and sandbox creation are recommended next steps. The guide points to the README for additional Windows, macOS, Linux and Docker options (lines 11–16).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Install the Stripe CLI”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the installation guide listed an operating-system script or npm and suggested login, agent tooling or autocompletion afterward (lines 7–11). On December 29, 2026, it tells users to paste the operating-system script into a terminal shell and start a new terminal session after installation. It now explains that the CLI updates automatically for script installations and users of alternate methods must update manually (lines 7–9). Sandbox creation replaces autocompletion among the recommended next steps, while login, agent tooling and the README link for additional installation options remain (December lines 11–16, November lines 9–11). These edits do not establish that npm or autocompletion became unavailable or that automatic updates first took effect in December.

Approved in the independent source review.

## S2550 · listen

`wiki/stripe-index.md` → `raw/stripe-cli-listen-2026-12-29.md`

**For “listen”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how developers use `stripe listen` to receive Stripe webhooks locally without configuring a Dashboard endpoint. Requests default to a sandbox and events use the account's default API version unless `--live` or `--latest` respectively is selected (lines 7–13, 53–57). For `--forward-to` or `--forward-connect-to`, select named snapshot or thin events with `--events`, or use `--all-snapshot` or `--all-thin`. Omitting selection causes an error. `*` is unsupported and each URL accepts only one format. `--events-from` defaults to your account and connected accounts. Use `@self` or `@accounts` to restrict the source. Connected-account forwarding defaults to the `--forward-to` URL (lines 9, 19–38, 45–46).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “listen”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 described all snapshot events by default, separate `--thin-events` selection with `*` available for all thin events, separate thin forwarding flags and a URL-only forwarding example (lines 9–10, 20–24, 39–46, 81–85). December 29, 2026 explicitly requires `--events`, `--all-snapshot` or `--all-thin` with either `--forward-to` or `--forward-connect-to`, otherwise the command errors. Named selection covers both formats, `*` is unsupported, and a URL cannot mix formats. Account filtering defaults to both your own and connected accounts (lines 9, 19–38, 45–46). For connected-account thin events, the guide recommends `--forward-to` with `--events-from @accounts` and `--all-thin` or named `--events`. It also recommends `--format json` in place of `--print-json` (lines 62–78). The older flags remain listed. The December basic example still shows bare `stripe listen` (lines 82–93), but the revised text does not establish its default event formats, removal of older flags or the behavior of any particular installed build.

Approved in the independent raw coverage review.

## S2552 · login list

`wiki/stripe-index.md` → `raw/stripe-cli-login-list-2026-12-29.md`

**For “login list”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide documents `stripe login list` for CLI users inspecting accounts and sandboxes currently authorized in the CLI. It highlights the active account or sandbox and shows whether sandbox or live mode is available for each entry. Use `reauth` to add accounts or change permissions and `switch` to change the active account or sandbox (lines 7–11).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “login list”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide described authorization for the current session and explicitly directed users to `stripe reauth` to authorize more accounts or sandboxes or change permissions (lines 7–9). On December 29, 2026, it described accounts and sandboxes currently authorized in the CLI and mentioned adding accounts or changing permissions with `reauth`, omitting the explicit reference to adding sandboxes (lines 7–9). Both captures retain `stripe login list`, the active context indicator, per-entry mode information and `switch` for changing the active context (lines 7–11). The edit establishes no change in authorization scope or removal of sandbox authorization support.

Approved in the independent raw coverage review.

## S2555 · open

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-open.md` → `raw/stripe-cli-open-2026-12-29.md`

**For “open”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells Stripe CLI users to run `stripe open <shortcut>` to open Stripe documentation or a Dashboard page in their browser. Dashboard shortcuts default to `/test/` URLs and ignore the sandbox selected in the CLI. Select the intended sandbox in the Dashboard to work with its data, or use `--live` to open live mode. Use `--list` to see supported shortcuts (lines 7–16 and 94–100).

Approved in the independent source review.

**What changed from November 7 to December 29 in “open”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide said `open` ran in a sandbox by default and described `--live` for Dashboard pages with `/test/` URLs (lines 9 and 99–100). On December 29, 2026, it clarifies that Dashboard shortcuts use `/test/` URLs by default and ignore the CLI's selected sandbox. CLI users must select the intended sandbox in the Dashboard to work with its data. `--live` still opens live mode (lines 9 and 99–100). The listed shortcuts changed from `dashboard/connect/collected` to `dashboard/connect/collected-fees`, `dashboard/products` to `dashboard/subscriptions/products`, `dashboard/tax` to `dashboard/tax-rates` and `dashboard/terminal/hardware/orders` to `dashboard/terminal/hardware_orders`. The products destination changed from `/test/products` to `/test/subscriptions/products`, and settings moved from `/settings` to `/test/settings` in the list (both dates, lines 37–38 and 71–82). These documentation changes do not establish a new runtime default or removal of the earlier names. Use `stripe open --list` to check supported shortcuts (December 29, lines 96–97).

Approved in the independent source review.

## S2556 · Plugin: Stripe pay

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-pay.md` → `raw/stripe-cli-pay-2026-12-29.md`

**For “Plugin: Stripe pay”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide documents using `stripe pay` to send money to another business identified by a Stripe profile. Financial-account transfers take priority. This workflow is in preview for eligible US and UK businesses making same-currency USD, GBP or USDC transfers. The sender needs a funded Stripe Treasury financial account and the recipient needs a Treasury financial account or a payout-enabled bank account linked to their Stripe profile. If the sender lacks an eligible financial account or the recipient lacks transfer setup, the command offers the recipient’s configured payment link when available. The user must complete Checkout. Returning or opening the URL sends no money. Fees and delivery timing vary by route (lines 7–11). Install with `stripe plugin install pay`. Authenticate through `stripe login` as an Administrator or Super Administrator, or use a restricted API key with Write access to Stripe Profiles, Money Management and Approval Requests. Verify the active account with `stripe whoami` (lines 17, 24–34). Use the exact recipient handle or profile network ID. If missing, verify candidates in Stripe Directory and ask the user to choose (lines 13–15). Review with `--format json --dry-run` without sending money or submitting an approval request. If confirmation is required, review the details with the user before rerunning with `-y` (line 22).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Plugin: Stripe pay”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide described the entire plugin as a preview for eligible US and UK businesses. On December 29, 2026, it applies that qualification to the priority financial-account workflow, retaining same-currency USD, GBP or USDC transfers, a funded Treasury financial account for the sender and a Treasury financial account or payout-enabled bank account linked to the recipient’s Stripe profile. December also explains that fees and timing depend on the route. If the sender lacks an eligible financial account or the recipient lacks transfer setup, the command offers the recipient’s configured payment link when available. The user must complete Checkout because returning or opening the URL sends no money (November line 7, December lines 7–11). November specified `stripe login`. December adds installation guidance and specifies OAuth login as an Administrator or Super Administrator or a restricted key with Write access to Stripe Profiles, Money Management and Approval Requests. Both direct users to verify the active account and exact recipient (November lines 9–13, December lines 13–17, 24–34). November recommended `--agent` or `--json` for review, `--yes` only after the user confirmed the recipient, amount, currency and source financial account, and `--dry-run` to validate without creating or sending a transfer. December explicitly says `--format json --dry-run` sends no money and submits no approval request. If confirmation is required, review the details with the user and rerun with `-y` (November lines 18–19, December line 22). These documentation changes establish neither removal of the older flags nor a rollout date or live account eligibility.

Approved in the independent source review.

## S2557 · pay

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-pay-send-transfer.md` → `raw/stripe-cli-pay-send-transfer-2026-12-29.md`

**For “pay”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 `stripe pay` guide documents sending money to another business by Stripe profile handle or network ID. Install the pay plugin. For a transfer, the sender needs an open financial account eligible for network transfers that supports the selected currency of `usd`, `gbp` or `usdc`. Interactive users can enter details in the form. A new `--format json` transfer requires recipient, amount and currency. One eligible account is selected automatically. With several, JSON callers must ask the user to choose and rerun with `--financial-account` (lines 7–11, 19–21, 39–52, 62–63). Agents verify the active account with `stripe whoami`, request login if authentication fails and review the exact transfer details, fees, timing, note and memo with the user using `--format json --dry-run`. This creates no approval request or outbound payment and needs no `-y`. After user confirmation, explicitly pass the selected account and remove `--dry-run` to submit. Review again and rerun with `-y` if `confirmation_required` returns (lines 23–28, 37). For `approval_required`, follow the exact returned resume command after confirmed approval or, for a Dashboard URL without `next_step`, let Stripe send automatically after approval without rerunning or polling. Resumable approvals expire after five minutes. Rejection or expiry sends nothing and the approval ID cannot be reused (lines 30–35). If the sender lacks an eligible account or the recipient lacks transfer setup, only a recipient is needed to return an available configured payment link. Insufficient funds or currency errors alone do not trigger it. `status: payment_link_available`, `payment_link_url` and `transfer_sent: false` mean no transfer was sent. Returning or opening the URL or using `-y` does not pay. The user enters the amount, checks the currency and completes Checkout (lines 11–15). The command page does not establish live eligibility or a CLI version.

Approved in the independent source review.

**What changed from November 7 to December 29 in “pay”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, `pay` described an instant financial-account transfer. `--agent` or `--json` required recipient, amount and currency and returned `confirmation_required` before sending. Agents reviewed the details with the user before rerunning with `--yes` and the exact source account. Completing an agent dry run also used `--yes` (lines 7–19, 28, 37–44, 57–64). On December 29, 2026, fees and timing depend on the route. Financial-account transfers take priority. If the sender lacks an eligible account or the recipient lacks transfer setup, a configured payment link can be returned using only the recipient. Insufficient funds or currency errors alone do not trigger fallback. JSON reports `payment_link_available` and `transfer_sent: false` with the URL. Transfer arguments do not carry over. The user must enter the amount, verify the currency and complete Checkout. Opening the URL or passing `-y` does not pay (lines 7–15). New JSON transfers still require all three arguments. With several eligible accounts, ask the user to choose and rerun with the selected account. `--format json --dry-run` completes without `-y` and creates no approval request or outbound payment. After user review and confirmation, explicitly pass the selected source account and remove `--dry-run` to submit. Review again and add `-y` only if `confirmation_required` returns (lines 19–28, 37, 46–52, 65–72). Both dates distinguish exact-command resumption after confirmed approval from automatic sending after Dashboard approval without `next_step`. Resumable requests still expire after five minutes, and rejection or expiry sends nothing (November lines 21–26, December lines 30–35). The edits do not establish that earlier flags stopped working, identify a release version or confirm live rollout.

Approved in the independent source review.

## S2561 · projects add

`wiki/stripe-index.md` → `raw/stripe-cli-projects-add-2026-12-29.md`

**For “projects add”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents `stripe projects add <provider>/<service>` for CLI users provisioning a service into their current project. The CLI authenticates with the provider, provisions the resource, saves encrypted credentials to `.projects/vault/vault.json` and writes environment variables to `.env`. Users must run `stripe projects billing add` before provisioning paid tiers (lines 7–16). For non-interactive use, `--config` accepts a provider-specific JSON string specifying plan tiers or provider options (lines 18–21). The reference does not establish individual eligibility or current provider availability.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “projects add”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the `openrouter/api` JSON-output example ended with `--auto-confirm`. On December 29, 2026, it ended with `--yes`. Both examples retained `--no-interactive` and `--json` (lines 40–47 in both captures). Readers following the December example would use `--yes`. The edit does not establish that `--auto-confirm` was removed, that the flags are equivalent or that confirmation requirements changed. Provisioning instructions, the paid-tier prerequisite and the separate plan-tier example remained unchanged (lines 7–38 in both captures).

Approved in the independent raw coverage review.

## S2569 · projects llm-context

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-projects-llm-context.md` → `raw/stripe-cli-projects-llm-context-2026-12-29.md`

**For “projects llm-context”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide describes how a Stripe CLI user can run `stripe projects llm-context` to list LLM guidance URLs for the project's active providers and sync each provider's guidance into a local skill file for AI coding agents. Use `--fetch` to print guidance inline or `--provider <name>` to limit it to one provider. The example uses the command alone. The page specifies no account eligibility or plugin version (lines 5–17).

Approved in the independent source review.

**What changed from November 7 to December 29 in “projects llm-context”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, `stripe projects llm-context` was documented as generating `AGENTS.md` for AI coding agents with provider documentation, quickstarts and environment variable names (lines 7–16). On December 29, 2026, the same command was documented as listing guidance URLs for the project's active providers and syncing each provider's guidance into a local agent skill file. The revised guide describes `--fetch` for inline guidance and `--provider <name>` for a single provider (lines 7–16). The example invocation stayed unchanged. The edit gives users a different documented output to look for without establishing removal of `AGENTS.md` generation or a rollout in any particular plugin version.

Approved in the independent source review.

## S2578 · projects upgrade

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-projects-upgrade.md` → `raw/stripe-cli-projects-upgrade-2026-12-29.md`

**For “projects upgrade”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference tells Stripe CLI users upgrading an already provisioned service to run `stripe projects upgrade` with `<provider>/<service>` or a resource name (lines 7–16). If billing is not set up, run `stripe projects billing add` first. The CLI prompts the user to select a higher plan tier and confirm billing using the payment method on file (lines 7–9). The reference specifies no account eligibility rules or CLI version and does not establish that a charge or upgrade succeeded.

Approved in the independent source review.

**What changed from November 7 to December 29 in “projects upgrade”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, `stripe projects upgrade` documented `<provider>/<service>`, resource ID or provider name, with `supabase` as the provider-name example (lines 13–16, 26–29). On December 29, 2026, it documented `<provider>/<service>` or resource name, with `primary-db` as the resource-name example (lines 13–16, 26–29). Users following the December guidance can supply the provisioned resource’s name or keep using the provider/service form shown as `vercel/project` in both captures (lines 20–23). Both dates instruct users to set up billing first if needed, then select a higher plan and confirm billing with the payment method on file (lines 7–11). Neither capture identifies a CLI version or establishes that resource IDs or provider names stopped working.

Approved in the independent source review.

## S2582 · sandbox

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-sandbox.md` → `raw/stripe-cli-sandbox-2026-12-29.md`

**For “sandbox”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe CLI guide says logged-in users can run `stripe sandbox create [name]` to create a sandbox in their account. It copies live settings and data by default and prompts for an omitted name during interactive creation. To create a blank sandbox, log in with an active live account and pair `--create-blank` with `--country <code>`, which is valid only for blank creation. For `--non-interactive` creation under an active live account, supply a name and run `stripe login` afterward to authorize CLI access (lines 13–14, 32–36, 50–51). Logged-out users passing an API key get the associated account's Dashboard management page. Without credentials, users can create a claimable sandbox without an account using either `--email` or `--from-git`, never both. Git inference requires `git config user.email`, and `--full-name` overrides the inferred name (lines 16–20, 41–48). The CLI stores temporary credentials in the profile. The test key allows 1,000 requests per key in a fixed three-day window and 50 requests per second per key. Before credentials expire in seven days, use `stripe sandbox claim` to open the claim URL or add `--non-interactive` to print it. Complete the link to a new or existing Stripe account, then replace the temporary key with a regular sandbox API key for regular limits (lines 18–28, 53–56).

Approved in the independent source review.

**What changed from November 7 to December 29 in “sandbox”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, `stripe sandbox create` opened Dashboard management for logged-in users. The guide described logged-out creation as provisioning temporary test keys without an account (lines 7–13, 19–20). On December 29, 2026, logged-in creation instead creates a sandbox in the account and copies live settings and data by default. Logged-out users passing an API key get Dashboard management, while those without credentials get a claimable sandbox (lines 13–20). To avoid copying live settings and data, log in with an active live account and pair `--create-blank` with a two-letter `--country` code. For non-interactive creation under an active live account, provide a name and run `stripe login` afterward for CLI access. November described direct output only (November lines 36–37, December lines 32–36, 50–51). For claimable creation, `--email` and `--from-git` remain mutually exclusive alternatives. December explicitly requires Git email configuration for `--from-git` and lets `--full-name` override the inferred name (November lines 27–34, December lines 41–48). Both give seven days to claim. November described conversion to a full account and login afterward for permanent keys. December specifies linking to a new or existing account before temporary credentials expire and replacing the temporary key for regular limits. It documents temporary limits of 1,000 requests per key per fixed three-day window and 50 requests per second per key (November lines 9–13, 22–23, December lines 18–28). These edits do not establish a CLI release version or rollout date.

Approved in the independent source review.

## S2583 · Switch

`wiki/stripe-index.md` → `raw/stripe-cli-switch-2026-12-29.md`

**For “Switch”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide says CLI users can run `stripe switch` to select the account or sandbox for subsequent commands. They can select only accounts or sandboxes authorized through `login` or `reauth` (lines 7–11). Omit the ID to choose interactively. With an ID, the CLI selects a sandbox by default. Add `--live` to select live mode for the specified account (lines 15–21).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Switch”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 7 told users to omit the account ID to choose from an interactive list of authorized accounts and sandboxes. On December 29, 2026, line 7 describes the prompt the CLI displays when the ID is omitted. Line 9 changes “authorized during” `stripe login` or `stripe reauth` to “authorized with” the `login` or `reauth` commands. Both dates retain the authorization restriction, sandbox default with an ID and explicit `--live` option (lines 9 and 15–21). The example heading changed from “Switch to an account in a sandbox” to “Switch to a sandbox” while `stripe switch acct_1234` stayed the same (both dates, lines 31–34). These edits establish no change in access or command behavior.

Approved in the independent raw coverage review.

## S2584 · Telemetry

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-telemetry.md` → `raw/stripe-cli-telemetry-2026-12-29.md`

**For “Telemetry”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide says the Stripe CLI collects telemetry by default. CLI users can opt out by setting `STRIPE_CLI_TELEMETRY_OPTOUT=1`. After changing a shell startup file or running `setx` on Windows, open a new terminal session for the change to take effect (lines 7, 26–28). Collection covers command usage, errors, timing, operating system, CLI version, detected AI coding agent names, the active Stripe account ID, a random identifier generated and saved on the user's machine, API request IDs, flag names and some arguments such as the event name passed to `stripe trigger`. Unexpected-error reports include messages and stack traces with API keys, secrets and email addresses removed (lines 9–17). Stripe excludes credentials, personal information, source code, file contents, flag values and account business data (lines 19–24).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Telemetry”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe excluded command arguments, all Stripe account data, identifiable data, file names and paths from CLI telemetry (lines 18–25). On December 29, 2026, Stripe explicitly lists some arguments, flag names, the active account ID, a random identifier generated and saved locally, API request IDs and unexpected-error messages and stack traces stripped of API keys, secrets and email addresses (lines 9–17). The December exclusions cover account business data, personal information, source code and file contents. They no longer expressly mention file names or paths, which does not establish that the CLI collects them (lines 19–24). Both guides describe default-on telemetry and exclude credentials and flag values (November lines 7, 20–25, December lines 7, 19–24). November instructed users to set `STRIPE_CLI_TELEMETRY_OPTOUT` to `1` or `true` (lines 35–47). December specifies `1` and tells users to open a new terminal session after editing a shell startup file or using Windows `setx` (lines 26–28). The documentation does not establish a version-specific rollout or removal of support for `true`.

Approved in the independent source review.

## S2585 · terminal quickstart

`wiki/stripe-index.md` → `raw/stripe-cli-terminal-quickstart-2026-12-29.md`

**For “terminal quickstart”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, lines 7–9 identify `stripe terminal quickstart` as a removed Stripe CLI command that supported only the deprecated Verifone P400 reader. Developers testing a Stripe Terminal integration with a simulated reader are directed to Connect to a reader. The retained command label does not establish availability.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “terminal quickstart”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, lines 7–21 instructed developers to use `stripe terminal quickstart` with the Verifone P400, identified `--api-key` as the only supported flag and showed an invocation. On December 29, 2026, lines 7–9 explicitly state that the CLI no longer includes the command, identify the P400 as its only supported reader and as deprecated, and direct developers to simulated-reader testing guidance. The flag section and example are gone. The captures establish a change in documented guidance without identifying the removal release or establishing behavior in any installed CLI version.

Approved in the independent raw coverage review.

## S2589 · trigger

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-trigger.md` → `raw/stripe-cli-trigger-2026-12-29.md`

**For “trigger”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference directs developers testing webhooks locally to run `stripe trigger <event>` with a supported event. Run `stripe trigger --help` for the full list. The CLI sends Stripe API requests that create the necessary objects and may cause related events. For example, triggering `payment_intent.succeeded` also triggers `payment_intent.created` (lines 7–19). To identify a connected account, supply `--stripe-account <account_id>` (lines 151–152). For `--skip`, use the printed fixture step name. If a later step references the skipped step, the trigger fails at that later step. `--edit` cannot be combined with `--add`, `--remove`, `--override` or `--skip` (lines 163–167). The example’s success message does not establish webhook delivery or a live payment outcome (lines 171–188).

Approved in the independent source review.

**What changed from November 7 to December 29 in “trigger”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe CLI reference illustrated `--skip` with `cus_jenny_rosen`. On December 29, 2026, it tells developers to use names from `Setting up fixture for: <name>` and warns that the trigger fails at a later step if that step references a skipped one. Both dates prohibit combining `--edit` with `--skip`, `--add`, `--remove` or `--override` (both captures, lines 163–167). November presented the supported events as listed on the page and suggested `stripe help trigger`. December explicitly labels the list partial and directs readers to `stripe trigger --help`, which November already demonstrated (both captures, line 19, November lines 185–188, December lines 191–194). December spells out `<account_id>` for the same connected-account header (both captures, lines 151–152) and adds `payment_method` and execution messages to the invoice example (November lines 171–182, December lines 171–188). Both captures describe API object creation and possible extra events (lines 7–12). The revisions clarify how to select events and avoid broken dependencies without establishing when runtime behavior changed, whether event support changed or which CLI version is installed.

Approved in the independent source review.

## S2590 · Uninstall the Stripe CLI

`wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-uninstall.md` → `raw/stripe-cli-uninstall-2026-12-29.md`

**For “Uninstall the Stripe CLI”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide directs Stripe CLI users to run `stripe logout --all` to remove their login credentials before uninstalling. For the recommended installer, then delete the installation directory and configuration files. On macOS and Linux these default to `~/.stripe/bin` and `~/.config/stripe`. On Windows they default to `%USERPROFILE%\.stripe\bin` and `%USERPROFILE%\.config\stripe`. Use the directory specified by `STRIPE_INSTALL_DIR` if set during installation and the `stripe` subdirectory of `XDG_CONFIG_HOME` if set for configuration. Users who installed another way should uninstall using that same method (December 29, lines 7–13).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Uninstall the Stripe CLI”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

December 29, 2026 explicitly tells users of the recommended installer to delete the CLI installation directory as well as configuration files. It gives `~/.stripe/bin` on macOS and Linux and `%USERPROFILE%\.stripe\bin` on Windows, with `STRIPE_INSTALL_DIR` taking precedence if set during installation (lines 7–11). November 7, 2026 opened with npm uninstall guidance and gave configuration paths and Windows configuration deletion commands without identifying the installation directory (lines 7–11). Both guides tell users to run `stripe logout --all` first, respect `XDG_CONFIG_HOME` for configuration and reverse alternate installations using the original method (November 7, lines 9–13, December 29, lines 7–13). The edit clarifies which directory to remove and does not establish that npm support ended.

Approved in the independent source review.

## S2615 · Connect and the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts.md` → `raw/stripe-connect-accounts-v2-2026-12-29.md`

**For “Connect and the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Connect guide requires platforms creating a v2 `Account` with `recipient` to provide `contact_email` regardless of requested capabilities. Recipient enables transfers, and indirect charges require `stripe_balance.stripe_transfers`. Platforms can add configurations without recollecting supplied requirements. `merchant` enables payment acceptance and `customer` lets the platform bill the Account using `customer_account` where a Customer ID is accepted (lines 24–34, 86–88). Attaching an eligible `PaymentMethod` to a Customer-configured v2 Account makes it available as a `PayoutMethod` automatically. Global Payouts reuse requires recipient setup and activation (lines 101–105). To close a connected Account permanently, retrieve its `applied_configurations` and submit every configuration in any order. An omitted parameter or a missing or extra configuration causes `configs_must_match_to_close` (lines 117–135). Platforms can pass v2 Account IDs to v1 Accounts endpoints, which return v1-shaped responses and apply corresponding updates to v2. Existing platforms can manage v1-created Accounts through v2. With the v1 Account model, subscription billing requires separate Customers (lines 18–20, 107–115). Connected-account OAuth, recipient service agreements, `treasury`, `card_issuing_*`, deprecated capabilities and payment methods, and certain preview payment methods still require Accounts v1. New integrations might need to enable it first. Use Connect cross-border payouts for connected accounts in supported destination countries and Global Payouts for other recipients or unsupported destinations (lines 137–154).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Connect and the Accounts v2 API”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described Recipient transfers and required `stripe_balance.stripe_transfers` for indirect charges. On December 29, 2026, it retained that rule and explicitly required platforms to supply `contact_email` when creating a Recipient-configured Account regardless of capabilities requested (November line 32, December line 34). December adds automatic `PayoutMethod` availability when an eligible `PaymentMethod` is attached to a Customer-configured v2 Account, with Global Payouts reuse conditional on recipient setup and activation. It also adds permanent closure instructions requiring the platform to submit the Account’s exact `applied_configurations` in any order. Omission or mismatch causes `configs_must_match_to_close` (November lines 84–108, December lines 86–135). November directed cross-border payouts to Global Payouts. December directs platforms to Connect cross-border payouts for connected accounts in supported countries and to Global Payouts for non-connected recipients or unsupported countries (November lines 121–123, December lines 152–154). The v1 endpoint compatibility and mandatory v1 cases remain. December redirects the OAuth link and warns that new integrations might need to enable v1 support (November lines 18, 108–119, December lines 18–20, 137–150). The Merchant list drops the parenthetical v1 `payouts` mapping but retains `stripe_balance.payouts`. The Create example changes from `2026-10-28.preview` to `2026-12-16.preview`, and the SetupIntent example adds `pm_card_visa` and changes the Account ID placeholder (November lines 30, 43, 88–96, December lines 32, 45, 90–99). These edits establish neither removal of a capability nor a mandatory version, payment method or service rollout date.

Approved in the independent source review.

## S2618 · Compare SaaS platform configurations for Accounts v1 and Accounts v2

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts.md` → `raw/stripe-connect-accounts-v2-saas-platform-payments-billing-2026-12-29.md`

**For “Compare SaaS platform configurations for Accounts v1 and Accounts v2”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide recommends Accounts v2 for new SaaS Connect platforms. Assign Merchant to the connected business’s `Account` so it can collect shopper payments. Add Customer to that same `Account` so the platform can charge the business through Stripe Billing, including subscriptions. The platform can still collect application fees, and previously supplied requirements need no repeat collection (lines 7–19, 55–83). With Accounts v1, the platform must create a separate `Customer` for subscription billing and map the two IDs (line 40). Accounts v1 remains necessary for connected-account OAuth, recipient service agreements and requesting or managing `treasury`, `card_issuing_*`, deprecated capabilities, deprecated payment methods and certain public or private preview payment methods. New Connect integrations might need to enable v1 support first (lines 85–98). For cross-border transfers, use Connect cross-border payouts for connected accounts in supported countries and Global Payouts for other recipients or unsupported destinations (lines 100–102).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Compare SaaS platform configurations for Accounts v1 and Accounts v2”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 directed SaaS platforms to use Global Payouts for cross-border payouts (lines 103–105). December 29, 2026 directs them to use Connect cross-border payouts for connected accounts in supported destination countries and Global Payouts for recipients outside Connect or in countries without Connect cross-border payout support (lines 100–102). December also points connected-account OAuth readers to the Connect Standard accounts guide and says new Connect integrations might need to enable Accounts v1 support before using the v1 API. The v1-only cases, including OAuth, recipient service agreements and the listed capabilities and payment methods, remain unchanged (November lines 90–101, December lines 85–98). Both captures require a separate v1 `Customer` and ID mapping for subscription billing and describe Merchant and Customer configurations on one v2 `Account` with application-fee collection preserved. The table and heading edits do not alter those instructions or the requirement status mappings (November lines 27–88, December lines 27–83). The changes establish neither a rollout date nor a mandatory enablement step for every new integration.

Approved in the independent source review.

## S2621 · W-8 and W-9 additional verifications

`wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-api-accounts-update.md` → `raw/stripe-connect-additional-verifications-us-w8-w9-2026-12-29.md`

**For “W-8 and W-9 additional verifications”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide describes a private preview for US businesses. Platforms can request access through their Stripe account team or Stripe Sales. Accounts v2 is excluded. On Accounts v1 Create or Update, set `additional_verifications.us_w8_or_w9.requested=true` to require certified documentation from a connected account. Set it to `false` on Update to remove the requirement. The Create examples request `transfers` and `card_payments` without identifying them as general prerequisites (lines 7–15, 32–75 and 215–223). Non-US taxpayers complete W-8 and US taxpayers complete W-9. Connected accounts with Express Dashboard access can complete forms there. Platforms can direct others to Connect Onboarding (lines 17–22 and 463–486). The platform can configure immediate, time or processing-volume limits, separately or together. A new limit replaces earlier limits. If documentation remains outstanding when a limit triggers, Stripe can disable payouts or both payouts and payments until the requirement is satisfied (lines 256–355 and 361–373). Requesting a form does not confirm verification. The Retrieve examples show `us_w8_or_w9_tax_form` due and `status=unverified`. Stripe checks W-9 TINs against IRS records. Failure makes `individual.id_number` or `company.tax_id` currently due or past due according to business type. Listen for `account.updated` to check TIN status because repeated retrieval is unreliable and can cause rate limiting (lines 92–139, 151–198, 245–254 and 492–494).

PASS · Pass. December lines 7–22, 32–75 and 215–223 establish the US private-preview scope, Accounts v2 exclusion, platform requests and connected-account certification. Lines 92–139, 151–198, 245–254, 256–373 and 463–494 support the verification, enforcement and collection qualifications. The answer correctly distinguishes example capabilities from prerequisites and a request from successful verification.

**What changed from November 7 to December 29 in “W-8 and W-9 additional verifications”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 Accounts v1 Retrieve examples show `us_w8_or_w9_tax_form` where November 7, 2026 showed `tax_info.verification.document`. This affects `currently_due`, `eventually_due` and `past_due` in both `requirements` and `additional_verifications.us_w8_or_w9.requirements` for typed and typeless accounts. Both dates show `status=unverified` and `disabled_reason=requirements.past_due` (both captures, lines 92–139 and 151–198). Platforms comparing responses with the guide should recognize the revised example identifier. The request flag remains `additional_verifications.us_w8_or_w9.requested`, and both dates restrict the workflow to private preview for US businesses using Accounts v1, excluding Accounts v2 (both captures, lines 9–15, 67–75 and 215–223). Both standard W-8 Create examples change the second income type from `services_compensation` in November to `royalties_patents` in December, retaining `royalties_copyrights` first (both captures, lines 436–438 and 456–458). These example changes establish neither a live API migration nor removal of the earlier income value. November said Stripe automatically emailed connected accounts with Express Dashboard access about requirements and showed platforms selecting **New accounts only** during Dashboard setup (November lines 465–472 and 488–497). December still describes Express completion but omits the email statement and refers platforms to separate Dashboard instructions for enabling collection and setting defaults (December lines 465–472 and 488–490). This guide no longer supplies an automatic notification assurance or that setup sequence. It does not establish that emails stopped or that defaults changed. The advice to monitor `account.updated` for TIN verification and avoid repeated retrieval remains unchanged (both captures, line 254).

PASS · Pass. Both captures at lines 92–139 and 151–198 establish the changed requirement identifier across both account variants and requirement levels. Lines 436–438 and 456–458 establish the changed income example. November lines 465–497 and December lines 465–490 support the notification omission and revised Dashboard guidance. Both retain the TIN monitoring advice at line 254. The answer correctly limits conclusions about runtime behavior, email delivery and defaults.
