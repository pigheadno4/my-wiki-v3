# S58 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S4299 · Balance report

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-report-types-balance.md` → `raw/stripe-reports-report-types-balance-2026-12-29.md`.

**For Balance report, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Balance report to reconcile opening balance plus net activity excluding payouts, less bank payouts, against closing balance. Download the CSV from the Dashboard or choose an API report type and supply `interval_start` and `interval_end` (December 29, 2026, L9–29, L514–523). For itemized activity, versions 6 and 7 both list optional `link_funding_source_group` for applicable Link payments, but only version 7 of the two accepts `timezone` (L15–16, L85–88, L174–177). In version 7, `customer_tax_ids`, `tax_collected`, `tax_currency` and `tax_transaction_id` refresh daily and may be blank on new rows. Interpret `tax_collected` in major units of `tax_currency` (L164, L197–199).

PASS · Q1 covers the Stripe Balance report and its versioned API and CSV schemas. Reconcile opening balance plus net activity excluding payouts, less bank payouts, against closing balance. The Dashboard offers CSV download, and every listed API report requires interval_start and interval_end (December 29, 2026, L9–29, L514–523). Itemized activity versions 6 and 7 document optional Link funding source groups, with timezone listed only for version 7 of those two (L15–16, L85–88, L174–177). Version 7 warns that customer_tax_ids, tax_collected, tax_currency and tax_transaction_id refresh daily and may be blank on new rows. Tax collected uses major units of tax_currency (L164, L197–199).

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s itemized activity versions 6 and 7 documented `is_link` without a funding source group, and version 7 listed `customer_tax_ids`, `tax_collected`, `tax_currency` and `tax_transaction_id` without refresh guidance (L85–87, L163, L173–175, L195–197). On December 29, 2026, both versions added optional `link_funding_source_group` to the documented CSV schema for applicable Link payments. Version 7 clarified that those four tax fields refresh daily and may be blank on new rows (L85–88, L164, L174–177, L197–199). Both captures retained the same report IDs and run parameters, including required `interval_start` and `interval_end` (L13–29 in both), and expressed `tax_collected` in major units of `tax_currency` (November L195, December L197).

PASS · Q2 correctly compares the itemized activity schemas. November 7, 2026 documented is_link without link_funding_source_group in versions 6 and 7 and described the four version 7 tax fields without refresh guidance (L85–87, L163, L173–175, L195–197). December 29, 2026 added the optional Link funding source group to both documented schemas and the daily refresh and possible blank-row warnings to all four version 7 tax fields (L85–88, L164, L174–177, L197–199). Report IDs and run parameters remained identical (both captures L13–29), as did the major-unit definition of tax_collected (November L195, December L197).

## S3604 · API permissions reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-keys-permissions-reference.md` → `raw/stripe-keys-permissions-reference-2026-12-29.md`.

**For API permissions reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

When creating or editing a Stripe secret API key, search for the recommended permission by HTTP method and exact path. All permissions support direct calls, but `(Direct)` permissions cannot authorize Connect call patterns. For Accounts v2, assign read or write access for each configuration your integration uses. The merchant permission listed for `POST /v2/core/accounts` alone does not establish access to other configurations (December 29, 2026, L9–19, L761, L907–920).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 framed the table around restricted API keys and listed `v2_account_storer_write` for `POST /v2/core/accounts` (L9–13, L776). December 29, 2026 describes permission search when creating or editing secret keys, lists `v2_account_merchant_write` for that request and adds explicit read and write guidance for each Accounts v2 configuration (L9–15, L761, L907–920). Both retain the `(Direct)` restriction on Connect calls and recommend `invoice_read` for `POST /v1/invoices/create_preview` (November L13, L305, December L13, L307).

Approved in the independent source review.

## S1183 · Build a subscriptions integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-subscriptions-build-subscriptions-android-payment-element.md` → `raw/stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-12-29.md`.

**For Build a subscriptions integration, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Android Mobile Payment Element to sell fixed-price subscriptions. Create a Product, recurring Price and Customers v1 Customer, then send the selected Price and Customer IDs to the server. Create the Subscription with `payment_behavior=default_incomplete`, expand `latest_invoice.confirmation_secret` and return its client secret with the Subscription ID, Customer ID and ephemeral key. Flexible billing requires API `2025-06-30.basil` or later. The Android example uses SDK `24.2.0` and matching Financial Connections for US bank accounts (December 29, 2026 lines 26–44, 65–91, 110–114, 300–318, 336–379 and 801–844). Businesses collecting sales tax, VAT or GST should set `automatic_tax[enabled]=true` on Subscription creation. Without an active registration in the customer’s jurisdiction, Stripe calculates zero tax. Product `tax_code` is required for Managed Payments and optional otherwise (lines 141–157 and 320–328). PaymentSheet confirms the first PaymentIntent and handles required authentication. Its canceled, failed and completed callbacks describe the sheet outcome. For delayed methods, wait for verified payment success before fulfillment (lines 869–912). On the server, verify webhook signatures. Both `invoice.paid` and `invoice.payment_failed` carry an Invoice. Record the paid status and provision against the active Subscription and Product on `invoice.paid`. Notify the customer and request new card details on `invoice.payment_failed`. The `customer.subscription.deleted` event carries a Subscription and calls for access revocation. If you canceled through the API, skip handling already performed during that request. Cancellation is irreversible. To resubscribe, update billing information and the default payment method, then create a new Subscription on the existing Customer (lines 914–926, 998–1008 and 1044–1058).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Android Mobile Payment Element guide showed SDK and Financial Connections `23.25.1`, npm CLI installation and `rememberPaymentSheet`. Its Ruby example allowed unsigned parsing despite the signature verification instruction, and its plan-change client sent `priceId` while the handler read `newPriceId` (lines 171–173, 201–211, 962, 1009–1046 and 1180–1218). On December 29, 2026, the examples use `24.2.0`, a macOS or Linux installation script, `PaymentSheet.Builder`, signature verification for every webhook and matching `newPriceId` fields. Local snapshot forwarding now shows `--all-snapshot` with Stripe CLI `v1.51.0` or later (lines 65–67, 95–108, 869, 916–991 and 1087–1125). December also adds the Managed Payments product tax-code requirement and instructs businesses collecting sales tax, VAT or GST to enable automatic tax on Subscription creation, with zero tax where the business lacks an active registration in the customer’s jurisdiction (November lines 245–261 and 423–472, December lines 141–157 and 320–328). Both captures retain `default_incomplete`, first-invoice confirmation through PaymentSheet, the `2025-06-30.basil` minimum for flexible billing and the instruction to wait for successful payment before fulfilling delayed methods (November lines 456–472 and 999–1005, December lines 363–379 and 906–912).

Approved in the independent source review.

## S3577 · Setup Intents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-setup-intents.md` → `raw/stripe-js-setup-intents-2026-12-29.md`.

**For Setup Intents, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use `stripe.confirmSetup` in the browser to save a payment method for future use with Payment Element data or manual `confirmParams`. Collection before Intent creation requires both `elements` and `clientSecret`. A `confirmation_token` cannot accompany `elements`. Successful confirmation redirects by default. With `redirect: "if_required"`, handle redirect-based methods separately and read `{setupIntent}` on non-redirect success (December 29, 2026, lines 7–8, 16–39, 52–57). For ACH or Canadian pre-authorized debit microdeposit verification, call `stripe.verifyMicrodepositsForSetup` only in `requires_action` with `next_action.type` equal to `verify_with_microdeposits`. Use two positive integer cent amounts or a six-character descriptor code beginning with `SM`. Failure can arrive directly or through `setup_intent.setup_failed` (lines 1262–1282).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Stripe.js reference named `payment_intent.payment_failed` for asynchronous ACH or Canadian pre-authorized debit setup verification failure. December 29, 2026 resolves that ambiguity with `setup_intent.setup_failed`. Both retain direct errors, the `requires_action` and `verify_with_microdeposits` conditions, and the same verification inputs (November lines 1292–1308 and December lines 1266–1282). December also corrects ACH `checkings` to `checking` while retaining the `checking` default, removes the documented iDEAL `idealBank` branch, clarifies that self-collected iDEAL and SEPA data use no Element, retains the separate SEPA `iban` Element branch and moves the documented SOFORT bank country from `payment_method.country` to `payment_method.sofort.country` (November lines 233, 708–763, 1039–1088, 1163–1169 and December lines 233, 708–743, 1012–1060, 1135–1143). These are documentation changes. The captures establish no SDK rollout date.

Approved in the independent source review.

## S0542 · The PaymentIntent object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-api-payment-intents-object.md` → `raw/stripe-api-payment-intents-object-2026-12-29.md`.

**What exact operation does The PaymentIntent object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 Stripe reference defines the PaymentIntent response object and its attributes. It specifies no endpoint operation or request prerequisites (lines 5–12 and 69–78). Stripe returns compatible types from nullable `allowed_payment_method_types` in `payment_method_types`, considering parameters such as currency, amount and Customer. Read nullable `excluded_payment_method_types` separately (lines 77–78, 464–465 and 674–675).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe listed `vipps` in the PaymentIntent allowed enum but omitted it from the exclusion enum (lines 365–366, 464–465 and 623–627). On 2026-12-29, both enums include it (lines 365–366, 464–465 and 623–630). Account for `vipps` when reading exclusions. Interpret `livemode=false` as non-live, including sandbox objects, as 2026-12-29 clarifies (lines 647–648) beyond the test-mode wording on 2026-11-07 (lines 644–645). Keep the `shopeepay` identifier despite the revised ShopeePay / SPayLater label (both dates, lines 323–324). The revised lifecycle link leaves the seven statuses unchanged (2026-11-07 lines 715–737 and 2026-12-29 lines 718–740). These captures establish no request migration, rollout date or account eligibility.

Approved in the independent source review.

## S4198 · Forward card details to third-party API endpoints

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vault-and-forward.md` → `wiki/sources/source-stripe-vault-and-forward.md` → `raw/stripe-payments-vault-and-forward-2026-12-29.md`.

**For Forward card details to third-party API endpoints, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Vault and Forward API to send vaulted card details to a configured processor or token vault. The December 29, 2026 guide requires a dedicated Stripe account team, an eligible destination country and an eligible Stripe account registration country. Share test account IDs and production endpoint details with the team (lines 25–33, 338–348, 415–599). Create a `ForwardingRequest` with the exact URL, card reference, correctly typed placeholders, replacements and destination credentials. Exclude Link credentials and recollect card details if an expired or consumed CVC is required (lines 48–108). Stripe fills the destination request body and forwards it, then returns a `ForwardingRequest` object with request and response information (lines 245–249, 290). Check the destination result even when Stripe returns `200`. Forwarding does not confirm or capture a `PaymentIntent`, and a separate Stripe capture can duplicate a processor capture (lines 54, 727).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 list included Basis Theory, Evervault, PCI Vault, TokenEx, VGS and an own-vault link. December 29, 2026 directs vault integrations to a separate guide and omits those entries, which does not establish a loss of support. December adds `[prefix].api.checkout.com/payments` and `[prefix].api.checkout.com/tokens`, specifies `api1.tabapay.net:10443` for TabaPay, appends `.jsp` to Worldpay’s `paymentService` path and explains that Rewards Network card updates use `*` at setup and the member ID per request (November lines 348–420, December lines 348–413). Both captures retain dedicated account team access, the same destination and registration country lists, and forwarding HTTP `200` even for a destination `400` (both lines 31–33, November lines 422–596 and 734, December lines 415–589 and 727).

Approved in the independent source review.

## S1155 · Control which items appear on subscription invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-item-handling.md` → `raw/stripe-billing-scripts-item-handling-2026-12-29.md`.

**For Control which items appear on subscription invoices, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s account-level script to skip creation with `beforeItemCreation`, leave omitted items pending with `filterItems` or split selected items with `groupItems`. The December 29, 2026 public preview guide says to use `billing.recurring_billing_item_handling` without the prorations signup form. Different customers or subscriptions cannot have separate scripts. Eligible v1 Subscription Checkout Sessions run only the creation method, while attached billing cadences and v2 subscription actions exclude all methods. Filtering excludes one-off invoices with `pending_invoice_items_behavior=include`, and grouping skips preview invoices (lines 25–31, 43–47, 60–67 and 237–245). Cover every input key in creation and grouping, limit supplementary invoices to four and test in a sandbox. The examples use `doNotCreate` while validation lists `do_not_create` or `invoice` only. Errors trigger standard behavior for the affected operation (lines 19–21, 403–415 and 811–824). For `pending_if_incomplete`, payment of the latest-group invoice applies the update. Under the all-invoices setting the subscription remains `past_due` until every update invoice is paid. Under the most-recent-invoice setting other invoices do not affect status after application (lines 847–854).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed only the metered-versus-licensed routing script and directed authors to the prorations walkthrough (lines 35–45). On December 29, 2026, Stripe also described skipping partial-period prorations for metadata-selected products while retaining full periods, and skipping exactly zero-quantity metered items with an optional metadata restriction. The guide now specifies `billing.recurring_billing_item_handling`, says public preview requires no access request and tells authors to skip the prorations signup form (lines 35–47). It explains Dashboard labels from `@displayName` and adds a table distinguishing suppression, deferral and splitting (November 7 lines 73–82 and 233–239, December 29 lines 75–86 and 237–249). Both captures retain the same execution order, account and Checkout restrictions, four-supplementary-invoice cap and conflicting `doNotCreate` versus `do_not_create` spellings (November 7 lines 60–65, 235, 393–408 and 815–817, December 29 lines 62–67, 239, 403–415 and 822–824).

Approved in the independent source review.

## S0537 · Confirm a PaymentIntent

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-api-payment-intents-confirm.md` → `raw/stripe-api-payment-intents-confirm-2026-12-29.md`.

**What exact operation does Confirm a PaymentIntent document and what scope or prerequisite matters to a caller?**

Stripe’s 2026-12-29 reference documents `POST /v1/payment_intents/{id}/confirm`. Supply the existing PaymentIntent ID to attempt payment with its current or supplied method. Publishable-key requests require `client_secret`. With automatic confirmation, the client can handle `next_action` after `requires_action` without reconfirming. With manual confirmation, every attempt requires a secret key and the server must reconfirm when completed actions return the intent to `requires_confirmation` (lines 7–15, 29–33, 100–101, 421–422). The operation returns the resulting PaymentIntent. Success yields `succeeded` or `requires_capture` with manual capture. Failure yields `requires_payment_method` or `canceled` at the variable confirmation limit. Further calls after that limit cancel the intent (lines 9, 17, 665–667).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe listed `vipps` in `allowed_payment_method_types` but omitted it from the PaymentIntent Confirm exclusion list (lines 391–392, 432–601). On 2026-12-29, Stripe also listed `vipps` in `excluded_payment_method_types` (lines 391–392, 432–434, 594–595). To exclude Vipps for this payment, include `vipps` in that array. Keep `shopeepay` as the input despite the revised ShopeePay / SPayLater label (both dates, lines 349–350). The cURL example changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument (both dates, lines 29–33). Neither capture establishes rollout timing or account eligibility. Confirmation transitions and the returned PaymentIntent stayed the same (both dates, lines 7–17, 2026-11-07 line 664 and 2026-12-29 line 667).

Approved in the independent source review.

## S0550 · The Payment Method Configuration object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-method-configurations.md` → `wiki/sources/source-stripe-api-payment-method-configurations-object.md` → `raw/stripe-api-payment-method-configurations-object-2026-12-29.md`.

**What exact operation does The Payment Method Configuration object document and what scope or prerequisite matters to a caller?**

Stripe’s December 29, 2026 reference defines the `payment_method_configuration` object and its attributes. It specifies no create or update operation. Check `active` for use with new payments and `is_default` for the fallback when no configuration is specified. The nullable `application` and `parent` links concern child configurations (lines 172–184, 204–205, 261–262 and 309–310).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, Stripe described `livemode=false` for test mode and listed no `vipps` attribute (lines 282–283 and 369–373). On December 29, 2026, Stripe explicitly included sandbox objects under `livemode=false` and added nullable `vipps` for the single-use card wallet used in Norway (lines 282–283 and 369–376). Treat `false` as non-live and handle a nullable `vipps` object. These documentation changes establish neither a rollout date nor account eligibility.

Approved in the independent source review.

## S1250 · Use free trial periods on subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-free-trials.md` → `raw/stripe-billing-subscriptions-trials-free-trials-2026-12-29.md`.

**For Use free trial periods on subscriptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

To create a legacy Stripe subscription trial, supply a future Unix timestamp in `trial_end` or an integer `trial_period_days` from creation, up to 730 days. Use `trial_end=now` on update to end it immediately. Stripe recommends Trial Offers for new integrations (December 29, 2026, lines 7–15, 45–56). Signup can omit a payment method. Choose `cancel`, `pause` or `create_invoice` in `trial_settings.end_behavior.missing_payment_method` for trial end. Cancellation is immediate, pausing stops invoices until resume, and invoicing leads to `past_due` if the method is still missing at finalization. Reactivation after pause requires payment of the resumption invoice (lines 85–92, 301).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described `trial_end` as a timestamp and named Connect users for Accounts v2 general availability (lines 15, 39, 45). On December 29, 2026, Stripe explicitly told readers to replace the creation example with a future Unix timestamp and named both Connect and Global Payouts for Accounts v2 general availability (lines 15, 39). Both captures describe other Stripe users as in public preview with a preview version required for participants, retain the 730-day maximum and allow `trial_end=now` on update for immediate termination (both dates, lines 39, 45–56).

Approved in the independent source review.

## S0716 · The SetupIntent object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-api-setup-intents-object.md` → `raw/stripe-api-setup-intents-object-2026-12-29.md`.

**What exact operation does The SetupIntent object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 Stripe reference documents the returned `setup_intent` object and its setup status and intended future use. For client-side retrieval with a publishable key, use the SetupIntent’s `client_secret` and protect it with TLS, customer-only disclosure and no storage or logging. When `customer` or `customer_account` is present, successful setup attaches the method to that owner, and a method belonging to another owner of the corresponding type cannot be used. For a non-wallet `card_present` method, the Customer receives the latest attempt’s `generated_card` instead (lines 49–50, 370–373, 378–386, 594–595 and 609–622).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe’s SetupIntent object listed `vipps` among allowed types but omitted it from exclusions and described `livemode=false` for test mode (lines 340–341, 391–392, 550–554 and 576–577). On 2026-12-29, `excluded_payment_method_types` also lists `vipps`, and `livemode=false` explicitly covers every non-live object, including sandboxes (lines 340–341, 391–392, 550–557 and 579–580). Handle `vipps` when reading exclusions and avoid using `false` alone to identify a particular non-live environment. Keep the `shopeepay` key despite its revised ShopeePay / SPayLater description (both dates, lines 298–299). These object descriptions establish no rollout date or change to request requirements.

Approved in the independent source review.

## S3021 · Create a prorations extension with a script

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-extensions-scripts-build-prorations-extension.md` → `raw/stripe-extensions-scripts-build-prorations-extension-2026-12-29.md`.

**For Create a prorations extension with a script, what is the concrete task and what limits, prerequisites or decision points affect it?**

To customize mid-cycle subscription prorations, request private preview access for `billing.prorations` and package a TypeScript script in a Stripe App. The December 29, 2026 guide lists a Stripe account, logged-in CLI 1.52.0+, Apps plugin 1.19.0+, Generate plugin 0.11.5+, Node.js 22+ and pnpm 10+. A sandbox is recommended (lines 9–35). Migrate an existing `stripe apps create` app first, generate the extension and implement its interface. Edit `Config` to regenerate the Dashboard schema. Local tests and builds are optional (lines 99–125, 155–190, 192–212). After upload, wait for approval even in a sandbox. Production traffic requires live approval. For your own private app, API installation targets the newest processed upload and requires `private_test` or `private_live` matching the API key mode. Review still applies. Activate the installed extension in Billing customizations (lines 243–275).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 required extensions private preview access, specified pnpm 10 with 11 unsupported and described the globally unique app ID as fixed after first upload. December 29, 2026 scopes signup to private preview proration calculations, says public preview points need no signup, lists pnpm 10+ and allows changing the ID after upload (both captures, lines 11–13, 29–35, 66). December describes a default class, matching November’s class example despite its earlier function wording. It replaces the `ProrateItemsInput` example with `OverrideProrationDatesInput` and omits the detailed factor rules. These edits do not establish an API or calculation change (November lines 117, 172–197, 351–362, December lines 123, 176–184, 251–253). Both retain upload-location rules, the required app version bump for an extension version change and activation through Billing customizations (November lines 343–349, 376–378, December lines 243–251, 273–275). December explicitly requires review before sandbox installation and production approval for live installation, adds private App Install API instructions and gives two business days for initial review when additional review is required. Approval can take longer (November lines 364–374, December lines 253–271).

Approved in the independent source review.

## S1021 · Create an account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts-create.md` → `raw/stripe-api-v2-core-accounts-create-2026-12-29.md`.

**What exact operation does Create an account document and what scope or prerequisite matters to a caller?**

`POST /v2/core/accounts` creates and returns a Stripe Account for a company, individual or other entity with any combination of Customer, Merchant and Recipient configurations. A platform must be activated to create connected accounts. Identity verification is required beforehand when the platform bears negative-balance liability. Terms must be accepted before adding Merchant configuration, and platforms in mandated countries such as France need an Account Token. Check that the platform can request the intended capabilities and that the configurations support the selected Dashboard and responsibilities (2026-12-29, lines 7–14, 183–193, 231–233, 247–260, 271–281, 334–336).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, `unsupported_field_for_configs` mentioned only responsibilities and the three authority errors were absent (lines 270–279, 332). On 2026-12-29, check both `dashboard` and `defaults.responsibilities` against the Account’s configurations. Handle HTTP 400 `capability_management_not_distributable` when the platform cannot request that capability for connected accounts, `capability_not_distributable` when provisioning authority is restricted or rejected, and `configuration_not_distributable` when authority is unrequested or pending (lines 271, 279, 281, 335). Dashboard choices remain `express`, `full` and `none` (both captures, lines 183–193). The `2026-10-28.endive` example used `us` and timestamp-valued Customer and Merchant `applied` fields. The `2026-12-16.endive` example uses `US` and boolean `true` (both captures, lines 14–34, 85–107). Verify parsing against the API version you use. The examples alone establish neither a new validation rule nor a response type rollout.

Approved in the independent source review.

## S3820 · Embeddable pricing table for subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-pricing-table.md` → `wiki/sources/source-stripe-pricing-table.md` → `raw/stripe-payments-checkout-pricing-table-2026-12-29.md`.

**For Embeddable pricing table for subscriptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

Create the table under Dashboard Product catalog → Pricing tables, configure products and payment settings, then embed the generated script and web component with your publishable key. Replace the key in the embed if revoked. Customers proceed to hosted Stripe Checkout (2026-12-29, lines 30–49, 259). The table supports flat-rate, per-seat and tiered subscriptions and trials, with up to four products, three prices per product and three unique pricing intervals overall. Enable adjustable quantities and raise the default maximum of 99 for higher tiers. Usage-based pricing and intermediate signup steps are unsupported, and the table isn’t designed for Connect (lines 37–39, 299–307). To associate an existing customer, authenticate the user server-side and create a Customer Session with `components[pricing_table][enabled]=true`, using `customer_account` for a customer-configured Accounts v2 Account or `customer` for a Customers v1 Customer. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users, who must specify a preview API version (lines 193–221). Include the client secret in the table within 30 minutes and complete payment within another 30 minutes after rendering. Expiration before Checkout Session creation leaves the Session without an associated customer, while expiration after creation but before confirmation causes confirmation to fail (lines 241–245).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe described marketing features on the pricing table and named Connect users for Accounts v2 general availability (lines 75–77, 195–199). On 2026-12-29, the guide also describes displaying lost benefits during portal cancellation, customizing each feature’s cancellation wording and including Global Payouts alongside Connect for Accounts v2 general availability (lines 75–79, 197–201). Other Stripe users remain in public preview and must specify a preview API version. Both captures use `customer_account` for a customer-configured Accounts v2 Account and `customer` for a Customers v1 Customer. Only the Account ID placeholder spelling changed (November lines 191–217, December lines 193–219). Both retain 30 minutes to include the client secret and an additional 30 minutes from pricing table rendering to complete payment. Both say the pricing table isn’t designed for Connect (November lines 241–243, 305, December lines 243–245, 307).

Approved in the independent source review.

## S0767 · The Subscription object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-api-subscriptions-object.md` → `raw/stripe-api-subscriptions-object-2026-12-29.md`.

**What exact operation does The Subscription object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 Stripe reference describes the returned `Subscription` object and its attributes. It specifies no request operation. `customer` identifies the owning Customer, and nullable `customer_account` identifies the account representing that customer. A subscription default payment method must belong to the associated Customer, and a default source must also be chargeable (lines 141–147 and 200–213).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, Stripe listed no `collection_details` attribute and described `livemode=false` for test mode (lines 182–186 and 235–236). On December 29, 2026, Stripe documents nullable `Subscription.collection_details` for collection issues requiring attention and explicitly includes sandboxes in `livemode=false` (lines 182–189 and 238–239). Handle a null collection details object and avoid using `false` alone to identify test mode. These are response documentation changes with no stated rollout date.

Approved in the independent source review.

## S4112 · Dynamic payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dynamic-payment-methods.md` → `wiki/sources/source-stripe-dynamic-payment-methods.md` → `raw/stripe-payments-payment-methods-dynamic-payment-methods-2026-12-29.md`.

**For Dynamic payment methods, what is the concrete task and what limits, prerequisites or decision points affect it?**

Inspect source code or outgoing requests to identify static payment method lists and determine each call’s effective API version. Leave affected flows unchanged when a stop condition applies and continue with independent eligible calls. Preserve intentional lists or disablement. Skip unsupported or Terminal flows, uncertain versions or Connect contexts, and `PaymentIntent` flows using `confirmation_method=manual` or `error_on_requires_action`. Stop if code acts on immediate results without handling delayed outcomes through webhooks, or if server confirmation lacks a required `return_url` when redirects could become eligible and confirmation isn’t `off_session=true` (2026-12-29 lines 28–77, 112–120). For eligible `PaymentIntent` and `SetupIntent` creates before `2023-08-16`, remove static lists and set `automatic_payment_methods.enabled=true`. From that version onward, omission of both settings enables dynamic methods by default and explicit disablement requires stopping. Verify dynamic creation before removing lists from `PaymentIntent` updates or confirmations and `SetupIntent` updates. Omit the list on Checkout Session creation without adding `automatic_payment_methods`. Clear stored Subscription, Invoice or Payment Link lists with an empty string on update (lines 42–51, 81–106). Preserve required restrictions with endpoint- and version-supported controls or leave the call unchanged. Test immediate, redirect and asynchronous outcomes (lines 96–120, 233–241).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe instructed Checkout and advanced Payment Element integrations to remove `payment_method_types`, with explicit automatic enablement for advanced integrations before `2023-08-16` (lines 24–60). On 2026-12-29, Stripe retained those migration principles and added per-call checks, stop conditions and separate create and update instructions for Billing and Payment Links (lines 24–92). The December guide explicitly says `2026-09-30.endive` and later reject writable `payment_method_types` on `PaymentIntent` create, update and confirm, `SetupIntent` create and update, and Checkout Session create. Computed response lists can remain populated (lines 94–108). Both captures retain transaction exclusions, wallet-specific controls for Apple Pay, Google Pay and Link, and ranking using more than 100 on-session signals (November lines 89–105, 151, December lines 276–292, 338). December removes the named Bacs, Swish and TWINT examples without establishing a support change (November lines 109, 129, December lines 296, 316).

Approved in the independent source review.

## S0713 · Confirm a SetupIntent

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-api-setup-intents-confirm.md` → `raw/stripe-api-setup-intents-confirm-2026-12-29.md`.

**What exact operation does Confirm a SetupIntent document and what scope or prerequisite matters to a caller?**

Use Stripe’s `POST /v1/setup_intents/{id}/confirm` to confirm that the customer intends to set up the current or supplied payment method. Supply the SetupIntent ID and include its `client_secret` when using a publishable key. Check the returned SetupIntent for `succeeded` or follow `next_action` if it requires customer action. Failure leads to `requires_payment_method` or `canceled` at the unspecified confirmation limit (2026-12-29, lines 7–11, 23–26, 68–69, 371–372 and 400–402).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For Stripe SetupIntent confirmation, `radar_options` was absent on 2026-11-07 (lines 388–392) and documented as an optional object on 2026-12-29 (lines 388–395). Supply it if you want to configure Radar. Keep using `shopeepay` for the renamed “ShopeePay / SPayLater” entry. The curl example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive`. Neither capture establishes a required version migration or live availability. The documented setup outcomes and return semantics stayed the same (both dates, lines 7–11, 23–26 and 317–318, plus 2026-11-07 lines 397–399 and 2026-12-29 lines 400–402).

Approved in the independent source review.

## S3762 · Collect surcharges

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-surcharge.md` → `wiki/sources/source-stripe-surcharge.md` → `raw/stripe-payments-cards-surcharge-2026-12-29.md`.

**For Collect surcharges, what is the concrete task and what limits, prerequisites or decision points affect it?**

Merchants can offset card acceptance costs through PaymentIntent surcharges. Connected accounts can do so when their platform determines and collects their payment fees. The December 29, 2026 guide requires `2026-03-25.preview` through a public-preview SDK or version header and lists US credit cards up to 3%, Canadian credit cards up to 2.4% and all New Zealand cards up to 4% (lines 9, 33–41). Attach a payment method and send the surcharge amount or validation setting to check availability. The merchant remains responsible for applicable legal, network and acceptance-cost limits. Disabling technical maximum validation preserves regional and funding restrictions, and an explicit validation choice cannot be changed (lines 13–25, 46–59). Calculate and disclose the surcharge, include it in the total and specify it separately. The confirmation example sends `amount_to_confirm=1020` for a $10.00 subtotal plus $0.20 and returns `requires_capture`, so capture remains pending (lines 124–160). Never exceed the confirmed surcharge across captures or increase it through incremental authorization. Exclude invoices, including subscription invoices and hosted invoice page payments, and autocapture with partial authorizations. Implement full or prorated surcharge returns as required for refunds (lines 183–197, 209–215).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Stripe PaymentIntent guide ended its interoperability list with the exclusion for autocapture with partial authorizations (lines 207–216). The December 29, 2026 guide retains that exclusion and explicitly adds invoices, including subscription invoices and payments on the hosted invoice page (lines 207–217). November’s silence establishes neither earlier invoice support nor a rollout date. Both captures retain `2026-03-25.preview`, the US and Canadian credit-card limits of 3% and 2.4% respectively, the New Zealand all-card limit of 4% and the confirmed surcharge ceiling across captures (both dates, lines 33–41 and 183–184). The example identifiers changed from `PAYMENTMETHOD_ID` and `PAYMENTINTENT_ID` to `PAYMENT_METHOD_ID` and `PAYMENT_INTENT_ID`, and Sigma became Stripe Sigma in the reporting text. The request parameters and `payment_intents.amount_details_surcharge_amount` field remain unchanged (both dates, lines 71, 100, 137, 174, 187 and 205).

Approved in the independent source review.

## S4682 · Incremental authorizations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-incremental-authorizations.md` → `wiki/sources/source-stripe-terminal-incremental-authorizations.md` → `raw/stripe-terminal-features-incremental-authorizations-2026-12-29.md`.

**For Incremental authorizations, what is the concrete task and what limits, prerequisites or decision points affect it?**

To raise a Stripe Terminal payment total after confirmation and before capture, use a transaction made with the POS and reader fully online. Visa, Mastercard and American Express cover all merchant categories. Discover and UnionPay have category restrictions, and China UnionPay availability depends on country and reader type (December 29, 2026, lines 17–36). Request `payment_method_options.card_present.request_incremental_authorization_support=true` and `capture_method=manual` at creation. Explicit manual capture matters because iOS and Android SDK 6.0.0 onward and React Native SDK `0.0.1-beta.34` onward default to automatic-asynchronous capture (lines 40–55). Before confirmation use `update`. After successful client confirmation check `payment_method_details.card_present.incremental_authorization_supported` on the latest Charge (lines 135–137, 243). Send the higher total to `increment_authorization` on the server. Stripe attempts the difference, with a maximum of 10 attempts including declines. Success updates the amount. A decline preserves the earlier authorization and discards accompanying field changes (lines 247–260). A higher `amount_to_capture` normally attempts an increment and captures the updated total on success. Eligibility for on-receipt tips skips that attempt. Stripe still recommends checking for capture failures (lines 264–281).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Stripe Terminal guide labeled China UnionPay a private preview in listed markets and directed readers to Sales. On December 29, 2026, it referred readers to supported card brands by country and reader type. The eligible merchant categories stayed the same, and the revised wording alone does not establish wider access (both dates, lines 30–36). December’s Swift creation example uses `setRequestIncrementalAuthorizationSupport(true)` in place of `setRequestIncrementalAuthorization(true)`. Swift and Kotlin creation examples now set manual capture explicitly (November 7, lines 63–67, 91–95, December 29, lines 63–68, 92–97). Both guides already required manual capture and a request for incremental support, warning about automatic-asynchronous defaults from iOS and Android SDK 6.0.0 and React Native SDK `0.0.1-beta.34` (both dates, lines 40–44). The separate Swift confirmation example still omits both creation settings and the React Native confirmation example still omits the support request (November 7, lines 159–160, 208–212, December 29, lines 161–162, 210–214). The 10-attempt limit including declines and the on-receipt tipping exception to automatic increments at capture also stayed the same (November 7, lines 245, 264–266, December 29, lines 247, 266–268).

Approved in the independent source review.

## S1298 · How Capital affects your Connect integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-connect-integration.md` → `raw/stripe-capital-connect-integration-2026-12-29.md`.

**For How Capital affects your Connect integration, what is the concrete task and what limits, prerequisites or decision points affect it?**

Review how Stripe Capital affects connected-account payout calculations and reporting. When Stripe disburses financing, exclude the separate financing balance from platform-initiated payouts and distinguish the credit from Stripe’s independent payout. Direct partner disbursements do not appear in Stripe balance or payout activity (December 29, 2026, lines 92, 110–112). Withholding depends on the Connect charge type. Platforms that calculate or trigger payouts themselves should consult Withholding and manual payouts (lines 118–122, 142).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe already identified platforms using custom payout logic as readers and linked to reconciliation guidance for custom reporting (lines 13–15, 142). On December 29, 2026, Stripe added a specific Withholding and manual payouts link for platforms that calculate or trigger payouts themselves (line 142). Both captures retain the same restriction on platform access to financing funds and the same charge-type withholding bases (lines 110–112, 118–122). The change adds navigation without documenting a new payout rule.

Approved in the independent source review.

## S4262 · How Radar works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-how-it-works.md` → `raw/stripe-radar-how-radar-works-2026-12-29.md`.

**For How Radar works, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose a Stripe Radar plan and decide whether to enable screening for `SetupIntents`. The December 29, 2026 guide covers all payment attempt types on supported methods and requires enabling Radar for `SetupIntents` to screen setup attempts across supported methods. Lite covers essential card fraud prevention, card testing and alerts. Standard adds all-supported-method protection, Plus adds custom rules and transaction reviews, and Pro adds dynamic thresholds and customer abuse controls (lines 9–13, 19–22, 28–56). Standard, Plus and Pro charge per screened authorization or charge. You can’t disable Radar in the Dashboard. Eligible businesses can switch to Lite for fewer features and no additional charge. Contact your Stripe account team to change a custom plan (lines 80–82).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 excluded non-card `SetupIntents`. December 29, 2026 says enabling Radar for `SetupIntents` covers setup attempts for all supported methods (both lines 11–13). December clarifies Lite’s card payment scope and explains that you can’t disable Radar in the Dashboard. Eligible businesses can switch to Lite to avoid per-screen fees, while custom plan changes go through the Stripe account team (November lines 19, 78–84, December lines 19, 78–86). Both captures retain the same plan feature assignments, per-screen fees for Standard and above, mandatory first and post-method-change payment screening for Billing subscriptions, configurable successful renewal screening and no fees for skipped renewals. For Connect, Stripe still charges Radar account fees to the platform and bases transaction fees on the collecting account’s rate (November lines 24–76, 80–84, December lines 24–76, 80, 84–86).

Approved in the independent source review.

## S3677 · Migrating to new ACH Direct Debit APIs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-ach-migration.md` → `raw/stripe-payments-ach-direct-debit-migrating-to-new-apis-2026-12-29.md`.

**For Migrating to new ACH Direct Debit APIs, what is the concrete task and what limits, prerequisites or decision points affect it?**

Identify legacy Stripe ACH Direct Debit Charges by `payment_method_details.type` of `ach_debit` and migrate to `Checkout Sessions` for common workflows or `Payment Intents` for a custom flow. Enable ACH Direct Debit, test, move payments gradually and remove the legacy integration. Both APIs require an active mandate. To reuse Tokens API `BankAccount` objects as `PaymentMethod` objects with `Payment Intents`, create mandates first (2026-12-29 lines 9–11, 29–51, 59 and 80–86). For Checkout, `checkout.session.completed` means authorization with `payment_status` still `unpaid`. Use `checkout.session.async_payment_succeeded` or `checkout.session.async_payment_failed` for the outcome, or retain the corresponding Charge outcome listeners (lines 73–74).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe’s ACH migration table mapped Checkout success to `checkout.session.completed` and listed no failure equivalent, describing retries until Session expiry (lines 88–89). On 2026-12-29, it identifies `checkout.session.async_payment_succeeded` and `checkout.session.async_payment_failed` as the outcome events. Completion records authorization with `payment_status` still `unpaid`, and an incomplete Session that expires generates `checkout.session.expired` instead (lines 73–74). Both captures retain `payment_intent.succeeded` and `payment_intent.payment_failed` for Payment Intents and say existing `charge.succeeded` and `charge.failed` listeners can remain in use (2026-11-07 lines 88–89 and 2026-12-29 lines 73–74).

Approved in the independent source review.

## S1159 · Discount calculation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-stripe-authored-discount-calculation.md` → `raw/stripe-billing-scripts-stripe-authored-discount-calculation-2026-12-29.md`.

**For Discount calculation, what is the concrete task and what limits, prerequisites or decision points affect it?**

Stripe’s December 29, 2026 guide says custom coupons require no preview access request (line 9). Review the custom coupon limitations. For an available Stripe-authored script, you need no app upload. In the Dashboard, choose **Custom**, select the Stripe-authored script and wait for any app installation to finish before configuring it. Creating a coupon through the API with a Stripe-authored extension installs its app automatically if needed. Supply `type=custom`, `custom.extension.id` and `custom.configuration`. Verify the discount on a sandbox subscription invoice before live use (lines 19–37). You are responsible for correct configuration. In preview, Stripe may revert to standard functionality, pause subscription processing or both if customization fails or causes harm (lines 13–15). A percentage cap in the wrong currency yields no discount. Quantity promotions match exact, case-sensitive Product metadata, combine quantities across lines per eligible Product and discount the cheapest eligible units first. Purchase and free quantities must be integers of at least 0 and 1 respectively. Price-targeted discounts match exact, case-sensitive Price metadata and either sum percentages of matching subtotals or apply a fixed invoice-currency amount once per matching line, capped by line subtotal and invoice total. API percentages use fractions between 0 and 1 and monetary amounts use currency minor units (lines 39–58, 89–113, 135–158, 181–200).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 Stripe invited readers to request early access by email and gave Dashboard and API setup steps without explaining app installation or sandbox verification (lines 9–19, 27–40). On December 29, 2026 Stripe says custom coupons need no preview request and directs readers to review limitations. For available Stripe-authored scripts, no app upload is needed. Dashboard users wait for any installation to finish, while API coupon creation installs the app automatically if needed. Stripe also directs readers to verify the discount on the resulting sandbox subscription invoice before live use (lines 9, 19–37). Both captures retain the configuration responsibility and conditional preview fallback or subscription pause warning, the same custom coupon API fields and the same capped percentage, per-Product quantity and Price-targeted calculation rules (November 7 lines 23–25, 40, 44, 94–96, 138–142, 186 and December 29 lines 13–15, 33, 41, 91–93, 135–139, 183). The example’s change from **Buy quantity** to **Purchase quantity** leaves the thresholds and discounts unchanged (November 7 lines 132–138 and December 29 lines 129–135).

Approved in the independent source review.

## S3966 · MB WAY payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-mb-way.md` → `raw/stripe-payments-mb-way-2026-12-29.md`.

**For MB WAY payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For customers in Portugal paying in EUR, enable MB WAY in Stripe payment method settings if you use Stripe front-end products. Check the business location and settlement currency eligibility. Stripe lists B2C support and excludes B2B. Payments range from EUR 0.50 to EUR 5,000, with a default daily cumulative customer limit of EUR 1,000 adjustable up to EUR 10,000 in the app (December 29, 2026 lines 20–44, 180–184). Checkout allows one-time payments only and excludes setup mode. Invoices and subscriptions require `send_invoice` and customer payment of each hosted invoice. Off-session payments carry an unsupported mark and a private preview label (lines 113–131, 144–148). The customer enters their linked phone number and approves in the app within four minutes. Check the merchant page for payment status when MB WAY confirms the payment (lines 150–172).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe marked off-session MB WAY payments unsupported and listed Billing and Invoicing as supported (lines 114–130). On December 29, 2026, Stripe added “Private preview” to the unsupported off-session entry and explicitly listed Subscriptions under Billing (lines 113–131). The preview label establishes no account access. Both guides restrict Checkout to one-time payments, exclude setup mode and require `send_invoice` for invoices and subscriptions. Customers pay each hosted invoice themselves, so automatic recurring payments remain unsupported (November lines 143–147, December lines 144–148).

Approved in the independent source review.

## S1288 · Keep test subscriptions lean

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-test-clocks.md` → `wiki/sources/source-stripe-billing-test-subscription-cleanup.md` → `raw/stripe-billing-testing-bestpractices-2026-12-29.md`.

**For Keep test subscriptions lean, what is the concrete task and what limits, prerequisites or decision points affect it?**

Stripe’s December 29, 2026 guide recommends reusing a test clock for time-dependent subscription tests. The shortest billing interval governs advancement. Limit concurrent advances and wait for them to finish before retrying a `429`. Delete the simulation during teardown to delete its test customers and cancel their subscriptions (lines 15–26). Without a clock, record each subscription ID immediately after creation succeeds and cancel only the current run’s subscriptions during teardown, including after setup or assertion failures (lines 30, 62). Use a test key and suite metadata for backup cleanup with an age threshold exceeding the longest expected run (lines 64–79). Dashboard bulk cancellation requires permission to modify subscriptions and an eligibility count above 1,000. Review the count and choose subscriptions created more than 30 days ago or all cancelable test subscriptions. Only one cleanup can run per account, and the Dashboard reports completion or failure (lines 81–99). For handler-only tests, use Stripe CLI v1.51.0 or later with `--all-snapshot` and the listener’s signing secret. Fixtures may be unrelated to your subscription, so use an end-to-end test for the complete lifecycle (lines 101–119).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented the shortest billing interval as the constraint on clock advancement and showed a local fixture listener using `stripe listen --forward-to` without specifying a minimum CLI version (lines 17, 103–117). On December 29, 2026, Stripe also advised limiting concurrent clock advances and waiting for in-progress advances to finish before retrying a `429`. The listener example added `--all-snapshot` and requires Stripe CLI v1.51.0 or later (lines 17, 103–119). Both captures retain simulation deletion, immediate ID registration followed by run-scoped cancellation during teardown, metadata-based backup cleanup and Dashboard eligibility requiring permission to modify subscriptions and a count above 1,000 (both dates, lines 19–30, 62–99).

Approved in the independent source review.

## S1157 · Stripe-authored scripts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-stripe-authored.md` → `raw/stripe-billing-scripts-stripe-authored-2026-12-29.md`.

**For Stripe-authored scripts, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure and activate a prebuilt Stripe script in the Dashboard to change account-wide recurring billing behavior from the next applicable operation. Choose one script per extension point for customer balance, invoice item creation and routing, proration or discounts (December 29, 2026, lines 11–13, 25–35, 49). Stripe lists flexible-mode subscriptions from API version `2025-06-30.basil` and pricing plan and license fee subscriptions. Discount calculation also supports classic mode. When using Checkout Sessions, scripts requiring flexible mode run only with `mode=subscription` and `subscription_data.billing_mode=flexible`. Scripts exclude standalone invoices and INR invoices requiring India off-session e-mandates and cannot be shared through Connect with connected accounts (lines 50–55). You are responsible for configuration. In preview, Stripe may revert to standard behavior, pause subscription processing or both if customization fails or causes harm (lines 17–19, 59). First activation of a Stripe-authored script on an extension point selects the latest available version. Upgrades or reversions affect future operations immediately without changing processed invoices or events. Stripe recommends sandbox testing and minimizing mid-cycle changes (lines 63–65).

PASS · Q1 covers configuring and activating a prebuilt Stripe-authored Billing Script in the Dashboard. The answer correctly identifies account-wide application from the next relevant operation, one script per extension point, subscription and Checkout requirements, excluded invoices, Connect restrictions, configuration responsibility, preview fallback and prospective version changes. December 29, 2026, lines 9–19, 25–35, 49–55 and 59–65 support these claims.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s invoice item creation and routing catalog listed separating metered and licensed charges, and its INR e-mandate exclusion referred to India recurring payments (lines 27–28, 50). On December 29, 2026, the catalog also described skipping partial-period prorations for metadata-selected products while billing full periods, and skipping creation of metered items with exactly zero quantity, optionally restricted to products selected by metadata. The INR e-mandate exclusion now refers to India off-session payments (lines 27–30, 52). Stripe’s Control which items appear on subscription invoices guide distinguishes preventing creation from `filterItems`, which leaves existing items pending for a future invoice, and `groupItems`, which separates items across invoices (December 29, 2026, lines 243–245). These edits document catalog and wording changes without establishing a rollout or a change in actual eligibility. Both captures retain account-wide application from the next relevant operation, one script per extension point, the same subscription and Checkout prerequisites, and immediate version changes for future operations only (November lines 13, 47–49, 52, 61–63 and December lines 13, 49–51, 54, 63–65).

PASS · Q2 compares the Stripe-authored script catalog and eligibility wording. November 7, 2026, lines 27–28 and 50 show separate invoicing and the India recurring-payment exclusion. December 29, 2026, lines 27–30 and 52 add selective partial-period proration suppression and exactly-zero metered-item suppression and describe India off-session payments. The answer preserves full-period billing and optional metadata targeting without inferring a rollout. November lines 13, 47–49, 52 and 61–63 and December lines 13, 49–51, 54 and 63–65 confirm unchanged account scope, script limits, subscription and Checkout prerequisites and version behavior. The separate December 29 item-handling guide at lines 239–245 confirms that preventing creation, deferring existing items and splitting items across invoices are distinct operations.

## S1151 · Author your own scripts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-author-your-own.md` → `raw/stripe-billing-scripts-author-your-own-2026-12-29.md`.

**For Author your own scripts, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide recommends starting with a Stripe-authored script. For custom logic, implement the extension point’s typed interface in TypeScript, define a schema for adjustable values and upload the Stripe App with the CLI. Wait for review before sandbox installation, activate in the Dashboard and test. Production approval must precede live installation and activation. API installation also requires review. The two-business-day window covers initial review when additional review is required, with final approval potentially taking longer (lines 9–11, 27–31, 68–90). Only one script can run per behavior or extension point. Scripts cover flexible-mode subscriptions from API version `2025-06-30.basil` and pricing plan and license fee subscriptions. Discount calculation also supports classic mode. Checkout scripts requiring flexible mode need `mode=subscription` and `billing_mode=flexible`. Scripts exclude standalone invoices and INR invoices requiring India off-session e-mandates and cannot be shared through Connect. Verify your configuration and code. Errors trigger standard behavior for the affected operation (lines 19–21, 48–58).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described sandbox testing after upload and review before production execution (lines 74–76). On December 29, 2026, Stripe requires processing and review before sandbox installation through either the Dashboard or API, then Dashboard activation before testing. Sandbox approval may leave production approval pending. The two-business-day commitment applies only to initial review when additional review is required (lines 76–90). Prorations disappeared from the Billing list while the walkthrough remained, which does not establish withdrawal. The India e-mandate wording changed from recurring to off-session payments, retaining the INR qualification (November 7 lines 35–39, 52, 78 and December 29 lines 35–38, 51, 92). Both guides retain one script per extension point or behavior and immediate version changes for future operations without retroactive effects (November 7 lines 49, 63–65 and December 29 lines 48, 62–64).

Approved in the independent source review.

## S4680 · Extended authorizations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-extended-authorizations.md` → `wiki/sources/source-stripe-terminal-extended-authorizations.md` → `raw/stripe-terminal-features-extended-authorizations-2026-12-29.md`.

**For Extended authorizations, what is the concrete task and what limits, prerequisites or decision points affect it?**

To capture a confirmed Stripe Terminal payment later, set `payment_method_options.card_present.request_extended_authorization=true` and `capture_method=manual` at creation. On iOS and Android SDK 6.0.0, explicitly override the automatic-asynchronous default to qualify for extended authorization (2026-12-29, lines 19–32). Visa, Mastercard excluding Maestro and Cirrus, American Express and Discover have brand and merchant-category rules for extensions up to 30 days. Single-message methods such as Interac and eftpos are excluded. Connect users should match each connected account’s merchant category code to its business (lines 9–15, 118–124). After confirmation, use the Charge’s `payment_method_details.card_present.capture_before` because network rules can change. Missing the deadline cancels the authorization, releases the funds and moves the `PaymentIntent` to `canceled`. Visa’s nominal 30-day and 10-day windows are exactly 29 days 18 hours and 9 days 18 hours respectively. American Express requires capture within 30 days and by the end of the stay or rental (lines 110–126).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe’s Terminal guide required explicit manual capture for extended authorizations when creating a `PaymentIntent` with the iOS or Android SDK because SDK 6.0.0 defaults to automatic-asynchronous. The Swift and Kotlin examples omitted the setter (lines 19–21, 40–44, 68–72). On 2026-12-29, Swift adds `.setCaptureMethod(.manual)` and Kotlin adds `.setCaptureMethod(CaptureMethod.Manual)` to match that existing requirement (lines 19–21, 40–45, 69–74). The server and React Native examples, authorization expiration handling and card-specific validity rules stayed the same. The Charge still supplies the authorization’s capture deadline after confirmation (2026-11-07, lines 25–33, 90–124 and 2026-12-29, lines 25–33, 92–126).

Approved in the independent source review.

## S0146 · The Financing offer object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-api-capital-connect-financing-object.md` → `raw/stripe-api-capital-connect-financing-object-2026-12-29.md`.

**What exact operation does The Financing offer object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 Stripe Capital reference describes the `capital.financing_offer` object associated with a merchant account. It documents object attributes rather than a request operation. Every offer starts `undelivered`. Deliver it to its connected account using approved marketing materials before calling the separate `mark_delivered` endpoint (lines 36–43, 132–133, 150–151).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe’s Financing offer object omitted `country` from the attribute list and described `livemode: false` for test mode (lines 45–49, 93–94). On 2026-12-29, the reference added `country` as the connected account’s two-letter ISO 3166-1 alpha-2 code at offer creation and clarified that `livemode: false` includes sandbox objects (lines 45–52, 96–97). Interpret `country` as historical and `false` as non-live. These documentation changes establish no rollout date or new request input.

Approved in the independent source review.

## S0284 · Create a customer

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-api-customers-create.md` → `raw/stripe-api-customers-create-2026-12-29.md`.

**What exact operation does Create a customer document and what scope or prerequisite matters to a caller?**

Stripe’s `POST /v1/customers` creates and returns a Customer on success. When calculating taxes, supply `address`. Stripe recommends `tax`. If subscribing a customer without a valid source to automatic charges for a non-free plan, supply `source`. Passing it deletes any previous default source and makes the new source the default (2026-12-29, lines 5–16, 54–55, 115–123, 138–142).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For Stripe `POST /v1/customers`, the optional `marketing_attributions` array supported one attribution on 2026-11-07 (lines 87–88) and up to 10 on 2026-12-29 (lines 87–88). Allow up to 10 entries when validating against the December reference. The curl example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument (both dates, lines 13–14). This does not establish when the limit took effect or which API version first supported it. The documented results and errors are unchanged (both dates, lines 138–142).

Approved in the independent source review.

## S0241 · The Crypto Onramp Quote object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-crypto-onramp.md` → `wiki/sources/source-stripe-api-crypto-onramp-quotes-object.md` → `raw/stripe-api-crypto-onramp-quotes-object-2026-12-29.md`.

**What exact operation does The Crypto Onramp Quote object document and what scope or prerequisite matters to a caller?**

Stripe’s 2026-12-29 REST reference describes how to interpret a `crypto.onramp.quotes` object. It does not specify a retrieval request or caller prerequisites. Read `destination_network_quotes` by network at `rate_fetched_at` and check `livemode` before treating the quote as live. The example is non-live and does not establish network eligibility (lines 9–25, 172–177, 187–191, 205–206).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe listed Ethereum, Solana, Polygon and Bitcoin in the attribute prose, referenced `created` and `quotes`, and described `livemode=false` for test mode (lines 187–191, 205–206). On 2026-12-29, Stripe removed that list, aligned the pricing fields and explicitly included sandboxes among non-live objects (lines 187–191, 205–206). Use the returned `destination_network_quotes` keys and `rate_fetched_at`, and interpret `false` as non-live. The example stayed the same (both dates, lines 9–177). These edits establish no request change or network rollout.

Approved in the independent source review.

## S3950 · Machine payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-machine-payments.md` → `wiki/sources/source-stripe-machine-payments.md` → `raw/stripe-payments-machine-2026-12-29.md`.

**For Machine payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To charge agents per API call or service, have your server return a payment challenge. The agent presents a valid credential and Stripe settles in fiat to your Stripe balance. Use MPP for cards or stablecoins and x402 for stablecoins (December 29, 2026, L7–13, L24). MPP cards use SPTs with usage and expiration limits and a 0.50 USD minimum. SPTs cover all US states. Businesses elsewhere should check Stripe’s supported-country list (L26, L33–37). Stablecoin payments have a 0.01 OUSD minimum. MPP sessions permit sub-cent charges with a 0.01 OUSD settlement minimum. The table lists OUSD alongside USDC.e on MPP Tempo and USDC on MPP Solana and x402 Base, although the glossary says Tempo transfers use USDC.e (L26, L43–47). Check Open Standard’s geographic and use restrictions before building with OUSD. US stablecoin acceptance excludes New York. Outside the US, email `machine-payments@stripe.com` with your Stripe account ID to request access in 30+ countries. Enable Stablecoins and Crypto in the Dashboard and await Stripe approval for activation (L49–58).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s overview specified 0.01 USDC for both the stablecoin payment minimum and MPP session settlement minimum. It listed USDC.e on MPP Tempo and USDC on MPP Solana and x402 Base (L26–28, L45–49). On December 29, 2026, both minimums were expressed as 0.01 OUSD. Stripe added OUSD to all three network rows and instructed readers to check Open Standard’s geographic restrictions and prohibited uses before building. The glossary still says Tempo transfers use USDC.e, leaving OUSD transfer handling on Tempo unclear (L26, L43–53). Both captures retain the 0.50 USD SPT card minimum, sub-cent MPP session charging, New York exclusion for US stablecoin acceptance, non-US access requests for 30+ countries and Dashboard activation after Stripe approval (November 7 L26–28, L51–56 and December 29 L26, L49–58).

Approved in the independent source review.

## S0536 · Capture a PaymentIntent

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-api-payment-intents-capture.md` → `raw/stripe-api-payment-intents-capture-2026-12-29.md`.

**What exact operation does Capture a PaymentIntent document and what scope or prerequisite matters to a caller?**

Call Stripe’s `POST /v1/payment_intents/{id}/capture` with the required ID of an existing uncaptured PaymentIntent in `requires_capture`. Stripe cancels uncaptured PaymentIntents seven days after creation by default. Omitting `amount_to_capture` captures the full `amount_capturable`. Only when multicapture is available can you set `final_capture=false` to retain remaining funds. The generic Returns section specifies `succeeded` for a capturable PaymentIntent and an error for a non-capturable intent or invalid amount. It leaves the non-final multicapture status unspecified (2026-12-29, lines 7–9, 23–25, 79–80, 85–92 and 118–120).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For card charges on Stripe’s PaymentIntent capture endpoint, the 2026-11-07 reference said supplying `statement_descriptor` returned an error (lines 103–106). The 2026-12-29 reference says Stripe uses it as the suffix only when neither the capture request nor the PaymentIntent specifies `statement_descriptor_suffix`. Otherwise Stripe ignores it (lines 103–106). Set `statement_descriptor_suffix` explicitly for cards. Both dates retain the non-card `statement_descriptor` override and a 22-character maximum for each field (lines 103–113). The example changed from `2026-10-28.endive` with `capture_method=automatic` to `2026-12-16.endive` with `capture_method=manual` (both dates, lines 25 and 45). The documented `requires_capture` prerequisite and generic return rules remain unchanged (both dates, lines 7 and 118–120). The examples establish no rollout date or new capture requirement.

Approved in the independent source review.

## S1143 · Configure retention rules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-retention.md` → `wiki/sources/source-stripe-billing-retention-rules.md` → `raw/stripe-billing-retention-rules-2026-12-29.md`.

**For Configure retention rules, what is the concrete task and what limits, prerequisites or decision points affect it?**

Enable Stripe Billing retention rules in the Dashboard Rules tab to present targeted offers during customer portal cancellation. This disables existing retention coupons for cancellation flows. Disable rules to use those coupons again (December 29, 2026, lines 9–15). A price cannot appear in two active specific-price rules. Stripe checks the specific rule before the default and presents the first branch whose conditions all match. No applicable rule or matching branch means no offer (lines 21–24, 28–43). Choose a discount, downgrade or pause. Each subscription can redeem one retention discount, after which discount offers stop for that subscription only. Add product marketing features before offering a downgrade. If the customer accepts a downgrade, Stripe schedules the plan switch for the end of the current billing period. A branch cannot combine a discount and a downgrade (lines 49–68).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 restricted discount coupons redeemed through retention offers to a single use per customer and said the same offer would not reappear on the subscription where the customer redeemed it (lines 56–60). December 29, 2026 specifies one retention discount per subscription and excludes all subsequent discount offers on that subscription while allowing offers on others (line 58). December adds pause to the documented offer choices, with up to three months as an example, alongside November’s discount and downgrade options (November lines 52–70, December lines 49–52). Both guides prioritize a specific-price rule over the default and select the first branch whose conditions all match (November lines 23–31, 50, December lines 21–24, 43). December states the overlap restriction specifically for two active specific-price rules (line 21), where November said one active rule per price (line 26).

Approved in the independent source review.

## S1152 · Configure a script in the Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-scripts.md` → `wiki/sources/source-stripe-billing-scripts-configure.md` → `raw/stripe-billing-scripts-configure-2026-12-29.md`.

**For Configure a script in the Dashboard, what is the concrete task and what limits, prerequisites or decision points affect it?**

As of December 29, 2026, use Settings → Billing → Billing customizations to change a supported Billing behavior. Stripe automatically installs Stripe Billing Extensions on first setup of a Stripe-authored script. For your own script, package it in a private Stripe app and install it after review before configuration. Super Administrators, Administrators and Developers can configure and save scripts or install apps. Owners can also install apps (lines 9–18). Choose Customize, select the script and version, set options, save and confirm for immediate account-wide activation. New accounts default to the latest version. Choose Default, save and confirm to revert immediately (lines 26–48). You are responsible for configuration correctness. If your script errors, Stripe falls back to standard functionality for the failed operation (lines 20–24). Inspect Extension runs on a subscription or invoice or across the account in Workbench (lines 50–69).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described automatic installation at first script setup generally and mentioned CLI uploads (lines 9–17). On December 29, 2026, Stripe explicitly limits that setup instruction to Stripe-authored scripts and directs you to package your own script in a private app and install it after review before configuration. The configuration role list now says Administrator instead of Admin. Owners remain listed for app installation only (lines 9–18). Both captures retain configuration responsibility, fallback for the failed operation, the latest-version default for new accounts, immediate account-wide activation after confirmation and immediate reversion after confirming Default (November 7, lines 19–47 and December 29, lines 20–48). Monitoring still covers individual objects and account-wide runs. December links directly to Workbench Extension runs (November 7, lines 49–69 and December 29, lines 50–69).

Approved in the independent source review.

## S1050 · Create a person token

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-person-tokens-create.md` → `raw/stripe-api-v2-core-person-tokens-create-2026-12-29.md`.

**What exact operation does Create a person token document and what scope or prerequisite matters to a caller?**

`POST /v2/core/accounts/{account_id}/person_tokens` creates a single-use token for creating or updating a Person associated with the specified Accounts v2 Account. Use a live publishable key in live mode or either a secret or publishable key in a sandbox. The secret-key example paired with `livemode=true` conflicts with the live-mode rule (2026-12-29, lines 7, 12–14, 49 and 122–124).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For Accounts v2 Person Token creation, the 2026-11-07 reference restricted secret keys to test mode and left test-mode publishable-key use unclear (line 7). The 2026-12-29 reference explicitly allows either key type in a sandbox. Use a live publishable key in live mode despite the conflicting secret-key example and `livemode=true` response (lines 7, 12–14 and 49). The example version advanced from `2026-10-28.endive` to `2026-12-16.endive`, with no documented change to parameters, return type or errors (both dates, lines 14 and 54–134). These edits establish no rollout date.

Approved in the independent source review.

## S1025 · Retrieve an account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts-retrieve.md` → `raw/stripe-api-v2-core-accounts-retrieve-2026-12-29.md`.

**What exact operation does Retrieve an account document and what scope or prerequisite matters to a caller?**

Use Stripe’s `GET /v2/core/accounts/{id}` with an Accounts v2 Account ID to retrieve that Account. A v1 Account or Customer ID is invalid. Use the optional `include` array to expose additional fields. For KYC read, the connected account’s country must support KYC sharing and the account must be able to accept and have accepted the full service agreement (2026-12-29, lines 7–17, 93–121 and 127–134).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For Stripe Accounts v2 retrieval, the 2026-11-07 error table lacked the three KYC read errors (lines 123–133). The 2026-12-29 table distinguishes inability to accept the full service agreement, unsupported country and missing acceptance (lines 129–131). Handle these HTTP 400 cases separately. The optional `include` values and Account return type stayed the same (both dates, lines 93–121). The example version changed from `2026-10-28.endive` to `2026-12-16.endive`, `configuration.merchant.applied` changed from a timestamp to `true`, and `identity.business_details.address.country` and `identity.country` changed from `us` to `US` (both dates, lines 14, 32, 61 and 70). Verify parsing against the version you use before changing it. The examples alone establish no new validation rule or rollout date.

Approved in the independent source review.

## S3585 · Confirm iDEAL setup

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-setup-intents-confirm-ideal-setup.md` → `raw/stripe-js-setup-intents-confirm-ideal-setup-2026-12-29.md`.

**For Confirm iDEAL setup, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe.js reference uses `stripe.confirmIdealSetup` with the `SetupIntent` client secret to prepare SEPA Direct Debit for future payments. Additional integration requirements are documented separately (L7–13). Confirmation needs an attached `PaymentMethod`. Use one already attached without further data, supply an existing ID or let Stripe.js create and attach one (L15–17, L46–47). For self-collection without an `Element`, supply `payment_method.ideal.bank` and the customer’s required billing name and email (L62–74). Stripe.js redirects automatically by default and returns the customer to `return_url` after authorization. Set `options.handleActions` to `false` for manual redirection (L11, L33–40). Stripe recommends blocking resubmission and showing a waiting indicator while confirmation runs, which may take several seconds. On error, display it to the customer, restore the form and hide the indicator (L20–22).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Stripe.js `stripe.confirmIdealSetup` reference described a separate `idealBank` Element path and inconsistently referred to that Element under self-collection (L42–60, L84–97). On December 29, 2026, the reference lists existing and self-collected payment methods and explicitly says self-collection uses no `Element` (L42–70). This resolves the wording ambiguity without establishing that SDK support changed. Both captures retain the attached PaymentMethod requirement, automatic authorization redirect by default and manual override (both L11, L15–17, L38–40), along with the self-collected bank field and required billing name and email (November 7 L91–101, December 29 L64–74).

Approved in the independent source review.

## S1083 · List Received Credits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-api-v2-money-management-received-credits-list.md` → `raw/stripe-api-v2-money-management-received-credits-list-2026-12-29.md`.

**What exact operation does List Received Credits document and what scope or prerequisite matters to a caller?**

`GET /v2/money_management/received_credits` retrieves a list of Stripe Received Credits. The 2026-12-29 request example uses a bearer secret key and `Stripe-Version: 2026-12-16.endive`. The only documented inputs are optional `created`, `limit` and `page`. No financial account or status filter is listed (lines 5–15, 107–116). The response provides `data` and nullable next and previous page URLs (lines 120–129).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For Stripe’s v2 Received Credits list, the 2026-11-07 `2026-10-28.endive` example showed `bank_transfer.origin_type` and `bank_transfer.us_bank_account.network` (lines 12–15, 27–43, 59–75). The 2026-12-29 `2026-12-16.endive` example adds `amount_received`, shows bank details under `bank_transfer.originating_bank_account.aba` with a null `account_holder_name`, and shows ACH at `bank_transfer.network` (lines 12–15, 27–50, 66–89). Check response parsing against the API version you use. The examples establish no rollout or mandatory migration, and the documented filters, pagination and HTTP 404 `not_found` remain unchanged (2026-11-07 lines 93–121, 2026-12-29 lines 107–135).

Approved in the independent source review.

## S0384 · The VerificationReport object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ios-sdk.md` → `wiki/sources/source-stripe-api-identity-verification-reports-object.md` → `raw/stripe-api-identity-verification-reports-object-2026-12-29.md`.

**What exact operation does The VerificationReport object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 Stripe Identity reference describes the `identity.verification_report` response object, without specifying a request operation or access prerequisites. Callers should account for nullable check results and distinguish the nullable `verification_session` ID from the nullable `verification_flow` configuration token (lines 54–58, 66–85, 87–103).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe’s VerificationReport example used `document.address.zip` and described `livemode=false` for test mode (lines 25–30, 75–76). On 2026-12-29, the example uses `document.address.postal_code` and `false` explicitly covers every non-live environment, including sandboxes (lines 25–30, 75–76). Treat `false` as non-live and verify the address field against the applicable API schema before changing a parser. The example does not establish a runtime migration or rollout.

Approved in the independent source review.

## S0099 · The Billing Alert Notification object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-api-billing-alert-notifications-object.md` → `raw/stripe-api-billing-alert-notifications-object-2026-12-29.md`.

**What exact operation does The Billing Alert Notification object document and what scope or prerequisite matters to a caller?**

Stripe’s December 29, 2026 reference describes the `billing.alert_notification` object for a notification already sent, with no request operation or caller prerequisites specified. `action` distinguishes a threshold crossing from recovery below the threshold. `alert` identifies the generating alert and `notification_event` identifies the delivered event. For long-term audits, capture the full payload at webhook delivery because Events API retrieval is time-limited (lines 9–16, 38–45, 53–54 and 80–84).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The November 7, 2026 example shows `cadence` as null (line 18), while the December 29, 2026 example shows `billing_group` as null instead (line 18). Both references describe each nullable field as specific to spend threshold alerts grouped by the corresponding dimension, and both list only `usage_threshold` in the `alert_type` enum (lines 56–66 in each capture). Keep both fields distinct when parsing notifications. The example change establishes no rename, new availability or required migration.

Approved in the independent source review.

## S3591 · Confirm Sofort setup

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-setup-intents-confirm-sofort-setup.md` → `raw/stripe-js-setup-intents-confirm-sofort-setup-2026-12-29.md`.

**For Confirm Sofort setup, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use `stripe.confirmSofortSetup` with the SetupIntent’s client secret to set up SEPA Direct Debit for future payments using SOFORT bank details. Confirmation needs an attached PaymentMethod. Stripe.js can create and attach one from collected data, accept an existing ID or use one already attached without additional data. For self-collected data, put the bank country code in `data.payment_method.sofort.country` and supply the required billing name and email. By default, Stripe.js redirects the customer for authorization and back to `return_url` afterward. Set `options.handleActions` to `false` for manual redirect handling. The integration guide covers additional requirements (December 29, 2026, L7–18, L24–40, L58–77).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For `stripe.confirmSofortSetup` with self-collected data, the November 7, 2026 reference showed `data.payment_method.country` (L62–65). The December 29, 2026 reference shows `data.payment_method.sofort.country` (L62–67). Both require billing name and email (November 7 L66–72, December 29 L68–74). Both default `options.handleActions` to `true` and direct readers to set it to `false` for manual authorization redirects. December 29 removed the hyperlink from that instruction (both L36–40). The captures establish a documentation change, not a runtime rollout.

Approved in the independent source review.

## S3589 · Confirm SEPA Debit setup

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-setup-intents-confirm-sepa-debit-setup.md` → `raw/stripe-js-setup-intents-confirm-sepa-debit-setup-2026-12-29.md`.

**For Confirm SEPA Debit setup, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe.js reference directs you to call `stripe.confirmSepaDebitSetup` with the SetupIntent client secret on form submission. Confirmation requires a PaymentMethod. Supply an existing ID, omit `data` if one is already attached, or let Stripe.js create and attach one from collected data. The integration guide covers additional requirements (L7–17, L23–31). Use an `iban` Element or a self-collected IBAN without an Element, providing the customer's billing name and email in either case (L33–48, L56–61, L69–85). Confirmation may take several seconds. Stripe recommends blocking resubmission and showing a waiting indicator, then displaying any error, re-enabling the form and hiding the indicator on error (L19–21).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Stripe.js `stripe.confirmSepaDebitSetup`, the November 7, 2026 self-collected data introduction referred to an `iban` Element even though its fields described an IBAN object (L69–86). The December 29, 2026 introduction explicitly says to collect the data without an `Element` (L69–85). Both captures specify `payment_method.sepa_debit.iban` for the account number and require billing name and email for self-collected data. The separate Element route still takes an `iban` Element (both dates, L33–48). The wording clarifies the input choice without documenting a change in SDK behavior.

Approved in the independent source review.

## S1023 · List accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts-list.md` → `raw/stripe-api-v2-core-accounts-list-2026-12-29.md`.

**What exact operation does List accounts document and what scope or prerequisite matters to a caller?**

Stripe’s `GET /v2/core/accounts` lists Accounts and omits closed Accounts by default. Use a key authorized to list Accounts. KYC Read restricted keys are unsupported and the reference lists HTTP 403 `kyc_access_not_allowed_for_account_list` (2026-12-29, lines 5–16, 72–73, 98–100).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 List accounts reference did not list a KYC Read key error (lines 94–101). The 2026-12-29 reference documents HTTP 403 `kyc_access_not_allowed_for_account_list` for KYC Read restricted keys (lines 94–102). Use a key that permits `GET /v2/core/accounts`. The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (line 14 in both), while parameters and response attributes stayed the same (lines 58–92 in both). The captures establish no enforcement date or version trigger.

Approved in the independent source review.

## S0383 · List VerificationReports

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ios-sdk.md` → `wiki/sources/source-stripe-api-identity-verification-reports-list.md` → `raw/stripe-api-identity-verification-reports-list-2026-12-29.md`.

**What exact operation does List VerificationReports document and what scope or prerequisite matters to a caller?**

Stripe’s December 29, 2026 reference documents `GET /v1/identity/verification_reports` to list matching VerificationReports. The request example uses a secret key. All filters are optional, including `verification_session`, which accepts a VerificationSession ID or a VerificationIntent ID. The `type` filter supports `document` and `id_number`. Page size ranges from 1 to 100 objects and defaults to 10 (lines 5–15, 70–101).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For Stripe’s `GET /v1/identity/verification_reports`, the November 7, 2026 Returns text said `VerificationInent` even though the example showed `identity.verification_report`. The December 29, 2026 text confirms `VerificationReport` as the result type (both captures, lines 22–28, 99–101). The examples add a trailing colon to the curl secret-key argument, advance `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` and replace `document.address.zip` with `document.address.postal_code` (both captures, lines 13–14, 36–45). Keep the existing filter and pagination rules (both captures, lines 70–97). Check address parsing against your API version before changing it because the examples alone do not establish a runtime field migration.

Approved in the independent source review.

## S1105 · Accept payments after incorporating

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-accept-payments.md` → `raw/stripe-atlas-accept-payments-2026-12-29.md`.

**For Accept payments after incorporating, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe Atlas guide says to wait for Delaware incorporation, typically 1–2 business days after application submission, then open **Charge Your First Customers** in the Atlas Dashboard or **Activate Stripe Payments**. Supply a US phone number and enter a personal ID number in the business representative section. Before receiving the EIN, Atlas startups can accept cards, Apple Pay, Google Pay and Link, and transfer up to USD 100,000 from their Stripe balance to their bank account, subject to a possible first-payout wait (lines 15–23, 37). Additional methods become accessible after the EIN arrives. Atlas gives 5–7 business days for EIN retrieval with a US company address, phone number and US Social Security number, or possibly 10–45 business days if any are missing (lines 27–33).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe Atlas named US cards for pre-EIN acceptance and gave EIN retrieval times of 1–3 business days with a US company address, phone number and US Social Security number, or possibly 5–35 business days if any were missing (lines 15, 27–33). On 2026-12-29, the guide named cards without the US qualifier, Apple Pay, Google Pay and Link, and gave 5–7 business days with all three details or possibly 10–45 business days otherwise (lines 15, 27–33). Both captures require Delaware incorporation, a US phone number and a representative’s personal ID number for activation, retain additional payment methods after the EIN arrives, and describe pre-EIN bank payouts up to USD 100,000 with a possible first-payout wait (both dates, lines 19–23, 27, 37).

Approved in the independent source review.

## S1016 · Create an account token

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-account-tokens-create.md` → `raw/stripe-api-v2-core-account-tokens-create-2026-12-29.md`.

**What exact operation does Create an account token document and what scope or prerequisite matters to a caller?**

Stripe’s `POST /v2/core/account_tokens` returns an Account Token for creating or updating an Accounts v2 account without sending its data through your server. Use a live publishable key in live mode or a secret or publishable key in a sandbox. The secret-key example paired with `livemode=true` conflicts with the live-mode rule (2026-12-29, lines 7, 12–14, 42 and 61–63).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe required the application’s publishable key for live Account Token creation and allowed secret or publishable keys in test mode (line 7). On 2026-12-29, Stripe expressly required a live publishable key for live creation and allowed either key type in a sandbox (line 7). Follow that guidance despite the secret-key example paired with `livemode=true` in both captures (lines 13 and 42). The example version moved from `2026-10-28.endive` to `2026-12-16.endive` (both line 14). Neither the wording nor the example establishes a rollout or required upgrade. The optional inputs, return type and errors were unchanged (both lines 47–73).

Approved in the independent source review.

## S3593 · Confirm an ACH Direct Debit setup

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-setup-intents-confirm-us-bank-account-setup.md` → `raw/stripe-js-setup-intents-confirm-us-bank-account-setup-2026-12-29.md`.

**For Confirm an ACH Direct Debit setup, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe.js `stripe.confirmUsBankAccountSetup` with the SetupIntent’s client secret to record authorization for future ACH Direct Debit payments. Confirmation needs an attached PaymentMethod. Stripe recommends `stripe.collectBankAccountForSetup` for automatic attachment, or you can supply an existing ID or manually collected details in `data.payment_method` (December 29, 2026, L7–22). For manual collection, `billing_details.name` is required, with at least two characters each for the first and last names. `us_bank_account.account_type` accepts `checking` or `savings` and defaults to `checking` when omitted (L45–67).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For manually collected ACH Direct Debit details in Stripe.js `stripe.confirmUsBankAccountSetup`, the November 7, 2026 reference said “checkings or savings” (L45–50, L58–67). The December 29, 2026 reference clarifies that `data.payment_method.us_bank_account.account_type` takes `checking` or `savings` (L45–50, L58–67). Both specify `checking` as the default when omitted. The confirmation prerequisites and PaymentMethod options are unchanged (November 7 and December 29, 2026, L7–22). The correction does not establish a change in runtime behavior.

Approved in the independent source review.

## S1057 · List persons

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-persons-list.md` → `raw/stripe-api-v2-core-persons-list-2026-12-29.md`.

**What exact operation does List persons document and what scope or prerequisite matters to a caller?**

`GET /v2/core/accounts/{account_id}/persons` returns a paginated list of Persons associated with the specified Account. Use a v2 Account ID, since v1 Account and Customer IDs are rejected. For KYC read, the connected account’s country must support KYC sharing and the account must be able to accept and have accepted the full service agreement (2026-12-29, lines 5–15, 64–83, 89–96).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 List persons error table listed no KYC read errors (lines 85–95). On 2026-12-29, three new HTTP 400 entries distinguish an account unable to accept the required full service agreement, a country that does not support KYC sharing and an account that has not accepted the agreement. Check the connected account against the reported condition (lines 91–93). Pagination inputs and response attributes stayed the same (both dates, lines 64–83). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` and `data[0].address.country` changed from `us` to `US` (both dates, lines 14, 30). These examples establish neither a mandatory upgrade nor a casing rule, and the captures do not establish rollout timing.

Approved in the independent source review.

## S3597 · Verify with micro-deposits for setup

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-setup-intents-verify-microdeposits-for-setup.md` → `raw/stripe-js-setup-intents-verify-microdeposits-for-setup-2026-12-29.md`.

**For Verify with micro-deposits for setup, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use `stripe.verifyMicrodepositsForSetup` to verify a customer's bank account for future Canadian pre-authorized debit or ACH Direct Debit payments only when the SetupIntent is in `requires_action` with `next_action.type` equal to `verify_with_microdeposits` (December 29, 2026, L7–L11). Pass the SetupIntent client secret. Optional `data` lists `amounts` as two positive integers matching the deposits in cents and `descriptor_code` as a six-character code starting with `SM`, without specifying whether exactly one is required (L17–L25). Failure can surface directly or asynchronously through `setup_intent.setup_failed` (L14).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For `stripe.verifyMicrodepositsForSetup`, the November 7, 2026 failure note named `payment_intent.payment_failed` and linked to the Canadian debit payment acceptance guide (L14–L15). The December 29, 2026 note now identifies `setup_intent.setup_failed` for asynchronous verification failure and links to the setup guide (L14–L15). Both captures retain the synchronous direct error path, the `requires_action` and `verify_with_microdeposits` call conditions, the SetupIntent client secret and optional verification data (both dates, L7–L11, L14, L17–L25).

Approved in the independent source review.

## S0873 · The Onboarding Link object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-api-terminal-onboarding-link-object.md` → `raw/stripe-api-terminal-onboarding-link-object-2026-12-29.md`.

**What exact operation does The Onboarding Link object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 Stripe Terminal reference defines the `terminal.onboarding_link` object. It lists `apple_terms_and_conditions` as the link type, describes type-specific `link_options` and identifies the target Stripe account through nullable `on_behalf_of` (lines 11–18 and 25–34). Pass `redirect_url` to the onboarding user. It expires 30 minutes after creation, so create a new onboarding link if it expires (lines 36–37).

PASS · Q1. The December 29, 2026 reference defines the `terminal.onboarding_link` object. It lists `apple_terms_and_conditions` as the link type, describes type-specific `link_options` and identifies the target Stripe account through nullable `on_behalf_of`. Pass `redirect_url` to the onboarding user and create a new onboarding link if the URL expires 30 minutes after creation. The object example and Attributes support this answer at lines 11–18 and 25–37.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

Both the November 7, 2026 and December 29, 2026 captures describe `redirect_url` as the link passed to the onboarding user. November leaves its lifetime unspecified, while December documents expiry 30 minutes after creation and instructs callers to create a new onboarding link if it expires (line 37 in both captures). The iPhone example host changed from `register.apple.com` to `business.apple.com` (line 19 in both captures). Use the returned `redirect_url`. The example establishes neither a required host nor a rollout date.

PASS · Q2. For `terminal.onboarding_link`, November 7, 2026 and December 29, 2026 both describe the onboarding redirect at line 37. November specifies no lifetime. December documents expiration 30 minutes after creation and directs callers to create a new onboarding link upon expiry. Line 19 in both captures shows the example host changing from `register.apple.com` to `business.apple.com`. Use the returned `redirect_url`. The example establishes no required host or rollout date. The other documented attributes remain unchanged at lines 25–36.

## S4838 · Moving money using OutboundPayment v2 objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-money-movement.md` → `wiki/sources/source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments.md` → `raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-12-29.md`.

**For Moving money using OutboundPayment v2 objects, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide shows existing Treasury for platforms v1 integrations how to pay third parties from a financial account using v2 `OutboundPayment` requests illustrated with `2026-12-16.preview`. It warns against new v1 builds. Obtain the v1 funding ID, verify the recipient’s payout capability is `active`, supply the source and payout currencies, recipient and minor-unit amount, and meet both sending and receiving limits. Omitting the payout method selects the recipient’s default for that currency (L5–30, L136–168, L416–474).

- Domestic US RTP requires `rtp` in `to.payout_method_options.bank_account.preferred_networks`, active recipient `bank_accounts.rtp` and a supporting bank. Bank support cannot be checked in advance. US senders have a 0.01–1,000,000 USD RTP range. Arrival typically takes seconds to minutes. The guide suggests ACH or wire after an RTP creation error (L170–202, L426–434, L605–607).
- For private-preview US checks, request money manager and recipient paper-check capabilities before saving the destination with `check_send` and `usage_intent=payment`. Resolve each account’s requirements and wait for both statuses to be `active` before sending. Setup uses the connected account ID followed by `/` and the recipient ID for a connected account’s recipient, or the recipient ID alone for a platform recipient. Payment uses the connected account ID alone or omits `Stripe-Context` for platform funds (L242–301).

For financial-account destinations, both accounts must share a platform and belong to different connected accounts. Use `OutboundTransfer` within one connected account. The financial-account JSON example and form-encoded instructions disagree (L609–649). Cancel only while `cancelable=true`. A successful cancellation returns `canceled`. Posting confirms funds left the account without proving receipt, and a return credits funds separately (L216–226, L674–685).

PASS · Q1 concerns v2 OutboundPayment requests for existing Treasury for platforms v1 integrations. The answer correctly covers third-party payments, recipient capability activation, required inputs, currency-specific defaults, sending and receiving limits, domestic US RTP eligibility, private-preview check prerequisites, account context, financial-account destination restrictions, cancellation and the distinction between posting and receipt. December 29 evidence appears at L5–30, L136–202, L216–226, L242–301, L416–474, L605–649 and L674–685.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 and December 29, 2026 Stripe guides both cover v2 OutboundPayments for existing Treasury for platforms v1 integrations. The request examples move from `2026-10-28.preview` to `2026-12-16.preview`. Recipient capability verification, currency-specific default payout selection and the distinction between posting and receipt remain unchanged (November L11–28, L134–165, L186–194, December L11–30, L136–168, L222–226).

- November documented RTP routing and ACH or wire fallback. December retains that advice and adds `rtp` selection, active recipient `bank_accounts.rtp`, domestic US bank support without advance verification, typical arrival in seconds to minutes and a US sending range of 0.01–1,000,000 USD (November L375–382, L535–537, December L170–202, L426–434, L605–607). November began private-preview check setup with the destination and required `Stripe-Account` for attachments. December directs readers to request both accounts’ capabilities before setup, use `usage_intent=payment`, verify both are active before sending and omit the upload header for platform payments. Connected-account uploads still use the funding account owner’s ID (November L210–252, L282–296, December L242–301, L332–346).
- December expands receiving limits, including higher wire minima than API minima for Chile, Ghana and Laos. Madagascar’s 132,300 MGA minimum stays the same while its API value changes from `13230000` to `132300` (November L393–515, December L445–585). US sandbox account `000666666662` now keeps OutboundPayments and OutboundTransfers in `processing` instead of `pending`, aligning the OutboundPayment example with the unchanged status table. PayoutIntents remain `processing` (November L186, L1756, December L222, L1969). These documentation changes establish neither a rollout nor live account eligibility.

PASS · Q2 compares the same OutboundPayment guide across November 7 and December 29, 2026. The answer correctly identifies the preview version change, expanded RTP instructions, additional check capability and header requirements, receiving-limit additions, revised Madagascar API value and corrected US sandbox status. Recipient verification, currency-specific defaults, RTP fallback and the meaning of posting remain unchanged. November evidence appears at L11–28, L134–194, L210–252, L282–296, L375–515, L535–537 and L1756. December evidence appears at L11–30, L136–226, L242–301, L332–346, L426–585, L605–607 and L1969. Neither capture establishes live eligibility or rollout.

## S4646 · Tax for software platforms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-tax-for-platforms.md` → `raw/stripe-tax-tax-for-platforms-2026-12-29.md`.

**For Tax for software platforms, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide covers software platforms enabling Stripe Tax for connected accounts responsible for collecting, filing and reporting taxes (L7–15). Before enabling `automatic_tax`, the platform must confirm `active` settings, which establish only the head office address, a code for every line item through product `tax_code`, inline `price_data.product_data.tax_code` or account `defaults.tax_code`, and active registration in each collection jurisdiction. Missing both code sources causes Checkout Sessions and subscriptions to error, while missing registration yields `0.00` there (L107–112, L795–799). For Checkout, Payment Links, subscriptions and invoices using automatic tax, the liable connected account supplies missing product and shipping codes. When the price or applicable currency option has `unspecified` tax behavior, Stripe uses the catalog owner’s default tax behavior. The connected account owns the catalog for direct charges and the platform owns it for platform-created destination charges and separate charges and transfers. Explicit `inclusive` or `exclusive` values take precedence (L132–142).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described a preset tax code as required alongside the head office address and included at least one registration in connected-account setup (L95–107). December 29, 2026 explains that `active` confirms only the address, permits product codes to cover every line without a preset and identifies missing-code errors for automatic-tax Checkout Sessions and subscriptions (L75, L107–112, L793–799). November described account presets and product mapping (L121–125). December adds that for Checkout, Payment Links, subscriptions and invoices using automatic tax when the connected account is liable, that account supplies missing product and shipping codes. Stripe uses the catalog owner’s default tax behavior when the price or applicable currency option has `unspecified` tax behavior (L132–142). Both guides require product classification and active registration in the collection jurisdiction, with zero tax when registration is missing (November L101, L123–125, L748–758, December L81, L128–130, L765–775).

Approved in the independent source review.

## S4645 · Tax for marketplaces

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-tax-for-marketplaces.md` → `raw/stripe-tax-tax-for-marketplaces-2026-12-29.md`.

**For Tax for marketplaces, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs marketplace operators to determine facilitator or deemed seller status by jurisdiction first. A Connect platform responsible for indirect tax configures its own tax settings and registrations, integrates collection for jurisdictions with active registrations and retains tax for remittance (L9–27, L35–50, L546–552). For Payment Links, Checkout, subscriptions and invoices, use destination charges or separate charges and transfers with `automatic_tax[liability][type]=self`. Direct charges are unsupported in these flows (L68–103, L130–164, L192–229, L258–294, L324–359, L387–420). The guide discourages direct charges for custom PaymentIntents because the connected account controls refunds. The other two charge types use a separate Tax Calculation and require transaction recording and refund accounting (L447–529). For standalone invoices, adjust destination transfer or fee amounts before finalization, or wait until payment to reverse tax or transfer proceeds net of tax (L603–650).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the platform-liable marketplace guide required product classification and described a possible single-category preset and per-product mapping (L54–56). On December 29, 2026, it retained those options and clarified that Checkout, Payment Links, subscriptions and invoices using automatic tax fall back to separate platform product and shipping codes when the corresponding input lacks a code. For catalogs created on the platform account, `unspecified` price or applicable currency-option tax behavior inherits the platform default, while explicit `inclusive` or `exclusive` takes precedence (L54–60). Both captures use the platform’s head office, preset code and registrations. December drops November’s categorical exclusion of connected-account information without establishing a new use for it (both L35–38). The invoice tax links changed from `total_tax_amounts` to `total_taxes`, but destination transfer or fee updates still precede finalization and reversals or separate transfers still follow payment (November L605–646, December L609–650).

Approved in the independent source review.

## S4613 · Tax reporting

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-reports.md` → `raw/stripe-tax-reports-2026-12-29.md`.

**For Tax reporting, what is the concrete task and what limits, prerequisites or decision points affect it?**

Activate Stripe Tax and use **Quick actions** > **Export transactions** to select an itemized CSV for line-level or US sub-state reporting, or a summarized CSV for jurisdiction totals excluding non-taxable transactions. Completed transactions usually appear within 24 hours but can take up to 3 days (December 29, 2026 L19–25, L44–54, L163–173). For US or Canadian sales or use tax, check **Locations** > **Collecting and filing** > **View report** after the registration is active and its start date has passed. These Dashboard-only reports generally include imports and tax customizations and record reversals when they occur. Periods starting before January 1, 2026 and some 2026 reports depending on creation time exclude both categories and use the original transaction’s period. Refunds cannot be reassigned. Use an itemized export if the report section offers no report, or either CSV if the section is absent (L222–238, L244–248, L300–308).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 gave a maximum reporting delay of 24 hours and assigned location-report refunds to the original transaction’s period (L19, L196–208). December 29, 2026 says most completed transactions appear within 24 hours but some take up to 3 days. US and Canadian location reports generally include imports and tax customizations and assign refunds, credit notes and voids to the period they occur. Periods starting before January 1, 2026 and potentially some 2026 reports depending on creation time retain original-period reversals and exclude imports and customized transactions (L19, L222–238). Both guides prohibit refund reassignment and keep location reports Dashboard-only (November L200, L208, December L226, L238). December also documents four additional California software `taxability_reason` values, a customer volume export for the 5 million USD buyer direct-payment threshold and a separate private-preview address-change CSV that checks the preceding 12 months without determining liability or recalculating tax (November L84, L220–233, December L56–74, L110, L263–271).

Approved in the independent source review.

## S4604 · Custom Stripe Tax API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-payment-intent-custom.md` → `raw/stripe-tax-payment-intent-custom-2026-12-29.md`.

**For Custom Stripe Tax API, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 custom PaymentIntents guide lets you control when your server records tax and which line items it reverses. Choose the basic integration for automatic recording and reversals, or the built-in integrations for Checkout, Invoicing and Subscriptions (L9–29). Add Dashboard registrations for jurisdictions where you collect tax. Each calculation call incurs a fee. Charge `amount_total`, then after successful payment create a Tax Transaction with a unique reference using the calculation ID before it expires 90 days after creation (L49–73, L201–207, L228–246). Record each refund separately with a unique reversal reference. You can make up to 30 partial reversals per sale and cannot reverse more tax than collected. Fully reversing the sale also requires fully reversing each earlier partial reversal to avoid duplicate refunds (L258–267, L374–378).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the custom PaymentIntents guide directed readers seeking automatic tax transactions and reversals to the simplified integration at `/tax/payment-intent.md` (L9, L27, L849). On December 29, 2026, it directed them to Basic Stripe Tax API at `/tax/payment-intent/simplified.md` (L9, L27, L849). November called ship-from a beta and December called it a preview. Both required a supplied origin in certain states such as Illinois and physical goods in the shipment, with origin-based tax applying to both goods and services in mixed shipments (both L176–178). The `calculation` example switched from `{{TAX_CALCULATION}}` in November to `{{CALCULATION_ID}}` in December (both L241). Both guides retained manual recording after successful payment, 90 days to use the calculation ID and up to 30 partial reversals per sale (both L28, L230–236, L378). These edits establish no change in availability or API behavior.

Approved in the independent source review.

## S4601 · Collect tax on off-Stripe payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-off-stripe.md` → `raw/stripe-tax-off-stripe-2026-12-29.md`.

**For Collect tax on off-Stripe payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For payments processed outside Stripe, add registrations in the Dashboard and calculate tax server-side only where registered. Each call incurs a fee. Use `amount_total` for the customer charge. After payment succeeds, record the sale with a unique reference using the calculation ID by `expires_at`, 90 days after calculation creation. Later attempts fail. The transaction takes effect on creation, and subsequent rate changes do not recalculate its tax (December 29, 2026, L9–11, L20–44, L172–178, L199–217). The ship-from preview requires a supplied origin in certain states such as Illinois and physical goods. In mixed shipments that origin governs both goods and services (L145–149). Record refunds as uniquely referenced reversals using `mode=full` or `mode=partial`. Each sale allows up to 30 partial reversals, and reversing more tax than collected fails. Fully reverse earlier partial reversals separately when fully reversing the sale’s Tax Transaction to avoid duplicate refunds (L229–238, L252–254, L345–349).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described ship-from sourcing as beta and showed `calculation={{TAX_CALCULATION}}`. December 29, 2026 describes it as preview and shows `"calculation={{CALCULATION_ID}}"` (both dates L147, L212). Both require a supplied origin in certain states such as Illinois and a shipment containing physical goods, with the origin applying to both goods and services in mixed shipments. Both use the calculation ID until `expires_at`, 90 days after calculation creation (both dates L147, L203). The December wording preserves default live-mode threshold monitoring for recorded off-Stripe transactions and the eligibility, Tax Complete subscription and setup requirements for US tax registration and automated US filing. The simplified and custom PaymentIntent guide links were relabeled Basic Stripe Tax API and Custom Stripe Tax API without changing destinations (November 7 and December 29, 2026, L11, L702–703). These edits establish no change in access or API behavior.

Approved in the independent source review.

## S3007 · Manage webhook endpoints

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-webhook-endpoints.md` → `wiki/sources/source-stripe-events-manage-webhook-endpoints.md` → `raw/stripe-events-manage-webhook-endpoints-2026-12-29.md`.

**For Manage webhook endpoints, what is the concrete task and what limits, prerequisites or decision points affect it?**

For an existing Stripe webhook endpoint, use `v1` List Events to recover up to 30 days of events after an outage. Set `ending_before` to the last successful delivery immediately before the outage, select subscribed `types` and use `delivery_success=false` for pending deliveries or exhausted attempts at one or more endpoints. Auto-paginate chronologically and track in-progress and completed events. Manual recovery leaves automatic retries active for up to three days. Verify retries before deduplication, then skip completed events and return `200` (2026-12-29, lines 25–37, 69–101, 112–137). For direct webhooks, use the exact raw UTF-8 body, matching endpoint secret and `Stripe-Signature` with snapshot `constructEvent()` or thin `parseEventNotification()`. Only a valid `v1` HMAC authenticates the request. Ignore unsigned debug metadata for verification and restrict source IPs (lines 143–178, 239–241). For thin events, meet the SDK minimum for your language and release channel. The traditional handler verifies automatically with the secret and signature header. The documented cloud handler accepts the provider envelope without signature verification, and EventBridge is excluded on the public preview channel (lines 318–336, 351–374, 393–420). If Stripe failed to generate the original event, it is irrecoverable. In public preview, consult Workbench or subscribe to `v2.core.health.event_generation_failure.resolved` and poll the affected resource if needed. The example’s missing `impact.context` identifies the platform account (lines 266–278, 302–316).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, `delivery_success=false` described failed delivery to at least one endpoint. On 2026-12-29, it explicitly includes pending deliveries and deliveries that exhausted all attempts at at least one endpoint. Both retain the 30-day listing window, chronological auto-pagination with `ending_before` and automatic retries for up to three days (both captures, lines 27–37, 69, 101). November already required signature verification generally, but its Ruby retry example parsed JSON directly. December explicitly verifies before checking duplicates and returns `400` for invalid JSON or signature verification failure. Both skip completed events and return `200` (both captures, lines 101–143). December adds guidance to accept unknown header entries in any order, treat `v0` as test-only and never authenticate with unsigned debug metadata (November lines 225–235, December lines 161–165, 231–241). It also documents `webhook_write` access to event payloads and snapshots even without access to the triggering object, with dedicated restricted-key guidance (November lines 491–497, December lines 495–505). Workbench secret rotation retains immediate expiry and one signature per active secret, while the maximum delay changes from 24 hours to 7 days (November line 548, December line 560). The thin-event handler introduction drops its public-preview label. SDK minimums and the EventBridge exclusion on the public preview channel remain unchanged (November lines 312–332, 416, December lines 318–336, 420).

Approved in the independent source review.

## S4640 · Collect tax in the United States

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-united-states.md` → `raw/stripe-tax-supported-countries-united-states-2026-12-29.md`.

**For Collect tax in the United States, what is the concrete task and what limits, prerequisites or decision points affect it?**

Businesses selling to US customers, including sellers abroad, must assess physical and economic nexus and register separately where obligated. Stripe monitors economic thresholds only outside the business’s home region. Remote sellers can select Tax Complete’s **Register for me** option to have Stripe register on their behalf. After state registration, add it in Dashboard Locations to begin collection and choose how to file and remit (December 29, 2026, L9–16, L75–98). Sourcing generally follows the customer, subject to same-state exceptions, the zero-rated export treatment for cross-border goods when a foreign seller lacks registration in the customer’s state, and performance-location sourcing for event or amusement admissions with a relevant product tax code and performance address (L115–135). Marketplace facilitators generally collect and remit for third-party sellers under regional laws (L230–232).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed Pennsylvania as a same-state business-location exception. December 29, 2026 omitted it without specifying a Pennsylvania effective date. Both retained the general customer-location rule and the other listed exceptions (both L119–127). The 2026 Alabama Severe Weather Preparedness entry moved from February 21–23 to February 20–22, and December added Sitka, Alaska’s November 27–28 Sales Tax Free Days. Product tax codes still determine applicability (November L139–177, December L139–178). November pointed to Locations for completed transaction reports (L218). December directs readers to Tax > Quick actions > Export transactions for itemized and summarized exports and to Locations > Collecting and filing > View report for location reports. Location reports cover DC and all states except Alaska, Delaware, Montana, New Hampshire and Oregon, and exclude Puerto Rico (L219–228). Registration before Dashboard collection and the filing options stayed the same (both L13–16, L90–98).

Approved in the independent source review.

## S4597 · Account and customer tax IDs with Invoicing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-invoicing-tax-ids.md` → `raw/stripe-tax-invoicing-tax-ids-2026-12-29.md`.

**For Account and customer tax IDs with Invoicing, what is the concrete task and what limits, prerequisites or decision points affect it?**

For invoice and credit note PDFs, you can store up to 100 account IDs and five IDs per customer. Choose account IDs before invoice finalization, which locks them. Explicit `account_tax_ids` override automatic display and defaults. Automatic display requires `automatic_tax[enabled]=true` on the invoice, is unavailable in the Dashboard Invoice Editor and uses head-office IDs if none match the taxable location at finalization. API updates to stored IDs require deletion and replacement. (December 29, 2026 L17–26, L43, L71–81, L155, L404.) Stripe displays customer IDs even when invalid and checks only AU ABN, EU VAT and GB VAT against government databases. You must check customer details, decide how to handle `unverified` and manually verify `unavailable` IDs. For qualifying IDs with the required number format, Stripe Tax applies reverse charge or a zero rate according to applicable laws regardless of government verification. (L338–353, L382–389.)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed Uzbekistan TIN (`uz_tin`) as having no tax calculation impact and Uzbekistan VAT (`uz_vat`) as having an impact (L334–335, L342). On December 29, 2026, both were marked Yes (L326–327, L334). Both guides conditioned tax treatment on applicable laws and the required number format regardless of government verification, and limited Uzbekistan IDs to format checks (November L381, L394, December L373, L386). The Dashboard instructions moved account ID management from the **Tax** tab and **Set as default** (November L34, L63) to **General** → **Invoice tax information** and **Add to defaults**, then **Save** (December L34–37, L63–67). Both retained manual overrides ahead of automatic display and defaults, the automatic tax prerequisite and the finalization lock (November L22, L75–85, December L22, L71–81).

Approved in the independent source review.

## S4585 · Collect customer addresses

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-customer-locations.md` → `raw/stripe-tax-customer-locations-2026-12-29.md`.

**For Collect customer addresses, what is the concrete task and what limits, prerequisites or decision points affect it?**

For automatic tax, collect a recognized customer location even without an active registration. Stripe returns zero tax without registration there. Checkout collects the session address for Checkout and Payment Links. Outside those flows, you collect the address. The Tax API guide requires a complete request address without fallback. (December 29, 2026, L9, L22–24, L185–192, L304–310)

For Invoicing, Subscriptions and custom integrations, Stripe checks shipping, then Accounts v2 identity or Customer v1 billing, then default payment method billing details in invoice, subscription and account or customer order, then IP. Invalid shipping, identity or Customer billing stops fallback. Stripe recommends country and postal code and immediate validation through `configuration.customer.automatic_indirect_tax.validate_location` on Account update or `tax.validate_location` on Customer creation or update. US addresses need at least country and ZIP, Canada and India need country plus postal code or province, and elsewhere country alone can miss excluded territories. (L28–44, L105–121, L194–232, L292–296, L312–322)

Without a recognized location, automatic subscription invoices finalize without tax and ordinary payment collection continues. Stripe disables automatic tax on the invoice, subscription and any schedule’s current phase and defaults. Automatic standalone or manual finalization leaves a draft. Update and immediately validate the Account or Customer address if obtainable, otherwise disable automatic tax on the invoice and any affected subscription, then finalize manually. (L327–366)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide identified `tax.location.source` and described Customer v1 shipping, billing, payment method and IP precedence, immediate validation on creation or update and draft recovery (L17–41, L306–309, L337–350). On December 29, 2026, it retained that path and added `automatic_indirect_tax.location_source` for customer-configured Accounts v2. For Invoicing, Subscriptions and custom integrations, the account path checks shipping then identity before payment method billing details and IP. Invalid shipping or identity stops fallback. The guide recommends country and postal code in `identity` and `configuration.customer.automatic_indirect_tax.validate_location` set to `immediately` on Account update, including before manually finalizing a corrected draft (L17–44, L105–121, L312–320, L348–366).

Canadian and Indian examples switched from `province` to `state`, with Delhi shown as `DL`. The supported minimum remained country plus postal code or province (November L150–202, December L207–223). Missing location still allowed automatic subscription invoices to finalize without tax while standalone automatic and manual finalization left drafts (November L316–335, December L327–346).

Approved in the independent source review.

## S4619 · Standalone Tax APIs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-standalone-tax-api.md` → `raw/stripe-tax-standalone-tax-api-2026-12-29.md`.

**For Standalone Tax APIs, what is the concrete task and what limits, prerequisites or decision points affect it?**

For PaymentIntents or off-Stripe payments, use `Tax Calculations` to calculate tax and `Tax Transactions` to record transactions and handle reversals. Stripe requires an active registration in the customer’s jurisdiction to calculate nonzero tax. Use IP location for preliminary estimates only. For a customer-configured v2 `Account`, retrieve the associated `Customer` ID using the Account ID and pass it as `customer` because `customer_account` is unsupported. The calculation prefers the Customer’s shipping address, then its address, and uses line-item `amount` and `tax_behavior` over associated Price values (December 29, 2026, L9–11, L52–56, L148, L161–181). For Colorado or Minnesota, add a `state_retail_delivery_fee` registration and use a physical item tax code. Qualifying physical delivery of taxable goods triggers the fee even when shipping is free. Eligibility varies by item and state. The merchant must add the fee to the order total and remit it to the appropriate state tax authority, and remains liable if it goes uncollected (L276–300, L319).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe recommended against using IP location for final tax, said other Product values were ignored and gave Customer mappings without an Account lookup procedure (L52–56, L148, L161–177). On December 29, 2026, it explicitly instructed readers against IP-based final tax, specified that line-item `amount` and `tax_behavior` take precedence over an associated `Price`, and directed users of customer-configured v2 Accounts to retrieve the associated Customer ID because `Tax Calculations` does not support `customer_account` (L52–56, L148, L161–181). Both captures retained preliminary IP estimates, explicit line-item tax-code precedence over Product codes and shipping-address priority. December corrected the Illinois exclusive-tax breakdown and matched Colorado’s shipping request to the zero returned. The illustrative Colorado fee changed from 28 to 31 USD cents, without establishing a live rate change (November L230–255, L306–355, December L234–259, L310–359).

Approved in the independent source review.

## S1133 · Customer Tax IDs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-billing-customer-tax-ids.md` → `raw/stripe-billing-customer-tax-ids-2026-12-29.md`.

**For Customer Tax IDs, what is the concrete task and what limits, prerequisites or decision points affect it?**

Add the customer’s tax ID through the Dashboard, customer portal or Tax ID API to display it in invoice and credit note PDF headers. Replace an ID by deleting it and creating another. The API creation examples use EU VAT and distinguish `owner[customer_account]` for Accounts v2 from `owner[customer]` for Customers v1 (2026-12-29, lines 11, 249–287). You remain responsible for accuracy because an invalid ID can appear on an invoice. Stripe checks only the format for types other than AU ABN, EU VAT and GB VAT. Government checks establish ID validity without matching customer details, and Stripe does not continuously revalidate IDs (lines 186–219). When verification finishes, inspect `data.object.verification.status` in the Customer snapshot event `customer.tax_id.updated`. For a customer-configured Account, use the thin event `v1.customer.tax_id.updated` to retrieve the Tax ID through `related_object` and inspect `verification.status`. Its event reference is marked preview. Decide how to handle `unverified` under your compliance requirements and manually verify `unavailable` IDs. For applicable IDs, Stripe Tax applies reverse charge or zero rate according to law when the format is correct, regardless of government verification (lines 182, 231–242).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 table marked Uzbekistan TIN (`uz_tin`) `No` for tax calculation impact, while the 2026-12-29 table marks it `Yes`. Uzbekistan VAT (`uz_vat`) remained `Yes` (both captures, lines 174–175). Both guides give Uzbekistan IDs format checks only and condition Stripe Tax reverse charge or zero rating on applicable law and the required number format, regardless of government verification (both captures, lines 182–186, 219, 242). The Accounts v2 example changed `CUSTOMERACCOUNT_ID` to `CUSTOMER_ACCOUNT_ID` and the deletion example changed `TAXID_ID` to `TAX_ID`. The `owner[customer_account]` field and deletion endpoint stayed the same (both captures, lines 268–276, 290–294). These edits establish no rollout date or API contract change.

Approved in the independent source review.

## S4627 · Countries supported by Stripe Tax

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries.md` → `raw/stripe-tax-supported-countries-2026-12-29.md`.

**For Countries supported by Stripe Tax, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the December 29, 2026 table to check whether your business can be based in its jurisdiction and whether Stripe Tax covers sales to the customer’s location. Check the tax type, support date and product scope. All PTCs accepts any supported product tax code. Digital-only destinations require electronically delivered nonphysical items or services with a digital product tax code (L36–41, L43–150). For the private-preview fallback, define manual rules for unsupported regions and enable automatic tax. If the customer’s address is in an unsupported jurisdiction, Stripe automatically applies a rule matching the customer’s location and product tax code (L152–154).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, readers could submit an email address to request manual tax rules preview access (L16–26). The December 29, 2026 guide omitted that invitation and described the private-preview fallback. Define rules for unsupported regions and enable automatic tax. When the customer’s address is in an unsupported jurisdiction, Stripe automatically applies a rule matching the customer’s location and product tax code (L14–18, L152–154). Both captures retained the same business and customer location criteria, digital product code restriction, tax types and support dates (November 7 L48–162, December 29 L36–150).

Approved in the independent source review.

## S4600 · Monitor your obligations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-monitoring.md` → `raw/stripe-tax-monitoring-2026-12-29.md`.

**For Monitor your obligations, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Dashboard → Needs attention to review potential registration obligations and confirm local requirements yourself. Stripe Tax compares live-mode sales net of refunds using customer location, your preset tax code and local time windows, excluding your home US state or country. Outside sales include invoices marked paid outside Stripe, invoice-linked Payment Records, imports and Tax API transactions unless excluded. Connected-account sales count toward connected accounts by default. If the platform chooses liability, destination charges count with or without `on_behalf_of`, while separate charges and transfers require it. Platform application fees and PaymentRecords reported for connected accounts remain excluded. (December 29, 2026 L17–30, L40–72, L118–134, L150–161.) Downloads cover only the current threshold window and mustn’t be used for reporting (L142–148). Review regularly because emails aren’t guaranteed. Approaching emails apply at 90% or more of a monetary threshold before exceedance without requiring opt-in. Exceeded emails require Stripe Tax opt-in and can arrive without advance warning for a location without an active registration recorded in Stripe. If already registered with the authority, add your registration in the Dashboard. Neither email registers you or enables collection. (L165–198, L216–229.)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 required Stripe Tax opt-in for exceeded-only alerts, specified 10,000 USD in the previous year and described one- or two-day delivery with weekly batching. Emails went to the owner and grouped locations by revenue share (L169–176, L197–209). December 29, 2026 adds approaching emails at 90% or more of a monetary threshold before exceedance without requiring opt-in. Exceeded emails still require opt-in and generally prioritize one location without an active registration recorded in Stripe at a time by revenue share, with several possible for connected accounts. A business already registered with the authority can still receive an exceeded email and should add its registration in the Dashboard. Subscribed users also receive emails. Less than 10,000 USD over the past 12 months or little local revenue can prevent delivery, and same-type emails are at least seven days apart (L165–174, L186–198, L216–229). December clarifies outside sales including invoice-linked Payment Records, adds v2 Account as an address source and describes MCP review (November L11, L47, L71–74, L126–144, L165, December L23–30, L58, L82–84, L118–140, L161). Both guides retain live-mode monitoring outside the home US state or country and leave registration decisions to the business (November L15–17, L50–51, December L17–19, L61–62).

Approved in the independent source review.

## S4636 · Tax in the European Union

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-european-union.md` → `raw/stripe-tax-supported-countries-european-union-2026-12-29.md`.

**For Tax in the European Union, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs sellers to determine whether VAT registration is required under the applicable country rules and exemptions. Where required, register with the authorities, then add registrations in Dashboard Locations to start collecting VAT (L9–29). For sales exclusively through marketplaces responsible for collecting VAT, EU sellers of digital services or imported low-value goods need no customer-country registration, while non-EU sellers of digital services or goods need no VAT registration for those sales (L31, L77). EU sellers with total EU sales below 10,000 EUR in a calendar year who sell digital products or physical goods to individuals in other EU countries can use the small seller option and apply origin-country VAT (L35–45). Businesses with a head office outside the EU and no EU fixed establishment might need to register from their first EU sale (L70–73). For sales to EU individuals, these businesses can use Non-Union OSS for services, Union OSS for goods already in one EU country and shipped to another, or IOSS for imported consignments worth at most 150 EUR, normally through a local intermediary (L79–89). Export completed transactions through Dashboard Tax > **Quick actions** > **Export transactions**. File domestic returns in each registration country and separate returns for each OSS scheme in its registration country (L164–177).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide warned that non-EU businesses might need to register from their first EU sale and directed readers to Locations for completed transaction reports (L70, L161). On December 29, 2026, it retained the first-sale warning and explicitly specified both an outside-EU head office and no EU fixed establishment for that classification (L70–73). It now directs readers to Dashboard Tax > **Quick actions** > **Export transactions** for itemized or summarized exports and explains how to select one country, including an OSS country (L164–171). Both captures require domestic returns in each registration country and separate returns for each OSS scheme in its registration country (November 7 L163–167, December 29 L173–177).

Approved in the independent source review.

## S4583 · Collect customer tax IDs with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-checkout-tax-ids.md` → `raw/stripe-tax-checkout-tax-ids-2026-12-29.md`.

**For Collect customer tax IDs with Checkout, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide tells you to set `tax_id_collection[enabled]=true` when creating a Checkout Session and ensure customers provide only business IDs. Eligible customers can enter one ID and their legal business name. Checkout uses shipping location when available, otherwise billing, and suppresses the form for customers with saved IDs. Optional `tax_id_collection[required]=if_supported` requires tax ID information for payment in supported billing countries. The guide does not resolve mismatched locations (L9–37, L82). Full hosted pages, embedded full pages and embedded forms render the eligible form automatically when collection is enabled. With Checkout Sessions in `elements` mode, you can render the Tax ID Element client-side. The creation examples use `mode=payment` (L23–31, L52–97). Configure `customer_creation` to save collected information to a new Customer or customer-configured Account. Without creation, the ID remains available in `customer_details.tax_ids` (L33). For existing customers, `customer_update.name=auto` updates the name. `customer_update.address=auto` uses the entered billing address and replaces previously saved addresses. `customer_update.shipping=auto` uses the entered shipping address, replaces saved shipping addresses and requires `shipping_address_collection` (L39–46). The v2 Account name descriptions differ between `identity` and `display_name` plus `registered_name` (L50, L130). Checkout checks format during the Session. For Australian ABNs, EU VAT and GB VAT, government verification is asynchronous and can finish after `checkout.session.completed`. For IDs saved to Customers, inspect `data.object.verification.status` in the `customer.tax_id.updated` snapshot event. For customer-configured Accounts, retrieve the Tax ID referenced by `related_object` in the `v1.customer.tax_id.updated` thin event and inspect `verification.status`. Guest Sessions provide no verification result or tax ID update event. Save the ID to a Customer or customer-configured Account to receive results or verify independently. You remain responsible for validity, decide how to handle `unverified` and must manually verify `unavailable` results. Stripe Tax applies reverse charge or zero rating where applicable law permits based on required format regardless of government verification (L167–182).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Checkout’s guide described hosted and embedded pages together and showed a Customer Session response and tax ID retrieval using `owner.type=customer` with `owner.customer` (L97, L101–128). On December 29, 2026, it explicitly named full hosted pages, embedded full pages and embedded forms for automatic rendering. Both dates retained the optional Tax ID Element for Checkout Sessions in `elements` mode (L97 on both dates). Both captures already used `customer_account` in the Session creation request for an existing v2 Account (L48–55 on both dates). December added a `customer_account` Session response example under retrieval (L103–128) and instructions to list tax IDs associated with a v2 Account using `owner.type=customer` with `owner.customer_account` set to the Account ID (L130). Customer tax ID retrieval stayed the same (November L128 and December L159). The December Account retrieval passage names `display_name` and `registered_name` while setup still says `identity` (L50, L130). These documentation changes do not establish a launch. Uzbekistan’s `uz_tin` changed from No to Yes for calculation impact, while `uz_vat` remained Yes. Both guides qualified tax treatment by applicable law and required format regardless of government verification (November L151, L267–274 and December L182, L298–305). The one-ID limit, shipping-first location rule, saved-ID suppression, optional requirement for supported billing countries and asynchronous verification instructions were unchanged (November L17, L37, L82, L136–149 and December L17, L37, L82, L167–180).

Approved in the independent source review.

## S4606 · Collect customer tax IDs with Payment Intents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-payment-intent-tax-ids.md` → `raw/stripe-tax-payment-intent-tax-ids-2026-12-29.md`.

**For Collect customer tax IDs with Payment Intents, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Tax ID Element to collect only business tax IDs, even where personal IDs look similar. For saving and redisplay, enable both features on a `CustomerSession`, use the same `customer_account` or `customer` reference on the session and server-created PaymentIntent or SetupIntent, and initialize Elements with both client secrets. The December 29, 2026 session examples use `2026-12-16.preview`. Only the Account creation example requests `automatic_indirect_tax`. Without a session, use `getValue` for manual handling (L7–21, L23–116, L120–144). On submission call `confirmPayment` or `confirmSetup`. The guide ties saving to the Customer to successful payment and session permissions. Confirmation checks format only, and you remain responsible for validity (L116, L172–174, L203–205). For Australian ABNs, EU VAT and GB VAT numbers, inspect `data.object.verification.status` in the Customer’s `customer.tax_id.updated` snapshot event. For a customer-configured Account, use the `v1.customer.tax_id.updated` thin event to retrieve the Tax ID referenced by `related_object` and read `verification.status`. Apply your compliance rules to `unverified` and manually verify `unavailable` results. Real-time checks require Tax Complete or Tax Custom pricing (L207–226). Where applicable law calls for reverse charge or a zero rate, Stripe Tax uses the required number format regardless of government verification. If the customer must account for tax under reverse charge, issue an invoice stating “Tax to be paid on reverse charge basis.” instead of collecting tax (L218, L364–368).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide showed only Customer v1 setup using `customer` and a `2026-10-28.preview` session. It already distinguished Customer snapshot events from customer-configured Account thin events (L23–62, L155–158). On December 29, 2026, it added an Accounts v2 creation example requesting `automatic_indirect_tax` and showed `customer_account` on the session and PaymentIntent. Customer v1 retained `customer`. Both session examples now use `2026-12-16.preview` and retain the save and redisplay settings. The owner-specific verification instructions remained unchanged (L23–116, L209–212). Both captures listed Uzbekistan TIN and VAT for collection. The calculation impact for `uz_tin` changed from No to Yes, while `uz_vat` stayed Yes, subject to applicable law (November 7 L191–192, L301–308, December 29 L245–246, L355–362). These are documented changes, with no rollout date established.

Approved in the independent source review.

## S4648 · Tax rates

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-tax-rates.md` → `raw/stripe-tax-tax-rates-2026-12-29.md`.

**For Tax rates, what is the concrete task and what limits, prerequisites or decision points affect it?**

Merchants create and apply manual tax rates to invoices, subscriptions and one-time Checkout payments. The December 29, 2026 guide recommends them for fixed rates or providers without native integrations. Stripe does not automatically assign them. For automatic subscription and invoice calculations with providers such as Avalara or Anrok, use their native integrations (L9–15, L21). Creation requires `display_name`, `inclusive` and `percentage` with up to four decimal places. For address-based Checkout rates, some countries including the US require a two-letter `state` alongside `country` (L41–51). Each invoice line accepts up to ten rates, and explicit line rates override invoice defaults for that line (L87). The collecting business must remit tax and account for refunds using both Billing exports (L198–211).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide invited readers to enter an email to request preview access to manual tax rules (L13–23). On December 29, 2026, it described the rules as under development and invited readers to sign up for notification when ready (L259–269). Both used the same registration identifier. Neither establishes access or launch. The guidance for existing manual rates remained the same. Merchants define and apply them, with up to ten rates per invoice line and explicit line rates overriding invoice defaults (November L9, L99 and December L9, L87). Both recommended replacing `tax_percent` with tax rates for new invoices and subscriptions (November L239, L258 and December L227, L246).

Approved in the independent source review.

## S4610 · Register for sales tax, VAT, and GST

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-registering.md` → `raw/stripe-tax-registering-2026-12-29.md`.

**For Register for sales tax, VAT, and GST, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs businesses to identify applicable jurisdictions, register with their authorities before collection and record direct registrations in Stripe Tax through the Dashboard or Registrations API. Stripe recommends consulting a tax advisor. Stripe-assisted registrations appear automatically, with assistance described for US jurisdictions outside the business’s location and through Taxually outside the US (L13–23, L31–41). In the Dashboard, start immediately for an active registration or schedule collection for its effective date, optionally specifying the time, then confirm the rates. An active registration and complete setup establish the location’s Collecting tax status (L47–50, L79–87). Expiration permanently stops collection under that registration without automatically deregistering the business. Confirm obligations or alternative collection with the authority first. Active registrations cannot be paused, and restarting requires a new entry (L54–67).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide said a draft application needed to be submitted and defined a home rule city in parentheses (L86, L113). On December 29, 2026, it explicitly says the reader needs to submit the draft and gives the city definition its own sentence (L86, L113). Both captures require a separate registration for each home rule city where collection is wanted, except that Custom and Express Connect accounts lack separate home rule registrations and their Colorado and Alaska state registrations include all jurisdictions in the respective state (both dates, L113–115). The wording changes introduce no new registration or collection step. Both dates retain immediate collection for active registrations, scheduling for future effective dates and permanent expiration without automatic deregistration (L47–67).

Approved in the independent source review.

## S4587 · Tax exemptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-exemptions.md` → `raw/stripe-tax-exemptions-2026-12-29.md`.

**For Tax exemptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard or private-preview Tax Exemptions API to give a customer jurisdiction- and date-specific coverage in Stripe Tax. Activate Stripe Tax and set the customer to **Taxable** because global **Exempt** or **Reverse charge** overrides scoped entries. You must verify eligibility and certificates and retain required records. Third-party calculations are unaffected (December 29, 2026, L13–38, L68–74, L253). US coverage is statewide, Canadian coverage is federal across provinces or specific to a provincial tax, and other countries use country-wide coverage. API dates cannot be backdated, and the limit is 500 non-deleted exemptions per customer per mode (L44–46, L116–148). Full coverage of all purchases yields zero tax and `customer_exempt`. For California software, percentage MPU reduces the taxable amount and returns `taxable_basis_reduced` in the Tax Calculations API. A direct pay permit stops seller collection without establishing that the buyer owes no tax (L34–36, L295–303). Pass `customer` to Tax Calculations. For Invoices, Subscriptions and Checkout Sessions, reference an existing Customer and enable `automatic_tax`. The Checkout example uses `mode=payment` (L259, L334–378).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described exemptions as private preview, required external certificate management, treated identical locations and dates as duplicates and described matching exemptions as zero tax with `customer_exempt` (L17–21, L42, L195, L220–224). On December 29, 2026, the guide described Dashboard exemptions as generally available and both the Tax Exemptions and Tax Certificates APIs as private preview. It documented California software supporting certificates, retained the reader’s validation responsibility and clarified that attachment alone does not affect tax. Identical locations and dates need not establish duplication. California software results depend on treatment, including percentage MPU allocations that reduce taxable basis without changing the rate (L68–74, L199–205, L226, L252–254, L295–303). Dashboard deletion now includes saving the customer after confirmation and remains permanent (November L161, December L178–184). Both guides require Stripe Tax activation and **Taxable** status for scoped exemptions, retain the 500 non-deleted exemptions per customer per mode limit and reassess coverage on each subscription invoice (November L31–34, L128–131, L316, December L21–24, L145–148, L355).

Approved in the independent source review.

## S4593 · Import transactions into Stripe Tax

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-imports.md` → `raw/stripe-tax-imports-2026-12-29.md`.

**For Import transactions into Stripe Tax, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 public preview guide directs businesses to upload external sales through the Stripe Tax Dashboard for monitoring, reporting and filing. Exclude VAT-reportable purchases and Stripe-processed transactions. Use a CSV of at most 50 MB with a header, one row per line item, unique IDs across ordinary and shipping items and at most one shipping item per sale. Both `tax_rules_at` and `posted_at` must be on or after October 1, 2023 and no more than 31 days in the future (L22–34, L45–50, L63, L96–121, L166–184, L200–209). Imports cannot be deleted. Re-import corrections with the same `source_transaction_id`, `transaction_type` and `provider` and a higher `transaction_version`, or import a void to remove unintended liability. Review gross adjustments before filing because Stripe reports the supplied tax without automatically recalculating it (L150–164, L190–196, L211–224).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both the November 7 and December 29, 2026 guides required one CSV row per line item, allowed one shipping item per sale and supported historical periods from October 1, 2023 (November L34, L102, L232 and December L34, L104, L234). November identified the item IDs and required both dates without stating cross-item uniqueness or a future limit. December explicitly requires unique IDs across ordinary and shipping items and limits both `tax_rules_at` and `posted_at` to dates from October 1, 2023 through 31 days in the future (November L45–50, L63, L86–94 and December L45–50, L63, L96). For processed transactions to appear in some Stripe Tax reports and interfaces, November gave up to 2 days. December gives usually up to 24 hours and sometimes up to 3 days (November L236 and December L238).

Approved in the independent source review.

## S4582 · Automatically collect tax with the Checkout page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-checkout-page.md` → `raw/stripe-tax-checkout-page-2026-12-29.md`.

**For Automatically collect tax with the Checkout page, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs you to add an active registration for each jurisdiction where you must collect tax and set `automatic_tax.enabled=true` server-side on the full hosted or embedded full page Checkout Session. Sessions cover one-time and recurring purchases, while the examples use `mode=payment` and the no-code preview invitation covers only one-time Checkout payments (L7–13, L23–40, L49–51, L65–89). For new customers, set `customer_creation=always` to create the record with collected addresses and use shipping before billing. For existing Accounts v2 or Customers v1, pass `customer_account` or `customer` respectively. Collected shipping requires `customer_update.shipping=auto` and replaces any saved shipping address. Otherwise saved shipping takes priority, then saved billing by default or collected billing with `customer_update.address=auto` (L42–47, L61–63, L94–133, L168–207). Google Pay requires shipping collection or an existing customer with saved shipping. Check the latest calculation in `total_details.amount_tax` or the payment’s tax outcome in the Dashboard (L57–59, L242–244).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 the Checkout examples used “Stripe-hosted page” and “Full embedded page” and passed `CUSTOMERACCOUNT_ID` through `customer_account` (L65, L78, L108, L123, L143, L158). On December 29, 2026 the labels became “Full hosted page” and “Embedded full page” and the example placeholder became `CUSTOMER_ACCOUNT_ID`, with the same `customer_account` parameter (L65, L78, L108, L123, L143, L158). Both captures covered one-time and recurring Sessions, limited the no-code preview to one-time Checkout payments, and retained the same Session-wide tax inputs and Google Pay alternatives of collecting shipping or providing an existing customer with saved shipping (both L11–13, L38–40, L49–59). The wording and example changes establish no new integration requirement.

Approved in the independent source review.

## S4625 · Collect tax on usage-based rate card subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-subscriptions-rate-cards.md` → `raw/stripe-tax-subscriptions-rate-cards-2026-12-29.md`.

**For Collect tax on usage-based rate card subscriptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

To collect recurring tax on a Billing Meters rate card subscription, activate Stripe Tax and provide a valid customer location. Stripe recommends Metronome for new integrations unless you’re maintaining Billing Meters (December 29, 2026 L11–34). In the `2025-11-17.preview` Accounts v2 examples, request `automatic_indirect_tax` on creation and check the response for `restricted` status with validation details. An invalid location blocks automatic-tax subscription creation. Set `configuration.customer.automatic_indirect_tax.validate_location` on Account updates or `tax.validate_location` on Customer v1 creates and updates to `immediately`. Failed validation returns `customer_tax_location_invalid`. Address changes may affect other automatic-tax subscriptions’ future invoices (L128–245). Enable automatic tax in the Dashboard or use automatic bill settings on the `2026-12-16.preview` Billing cadence. The cadence requires the associated Customer ID even for an Account. Choose automatic charging or manual invoice payment, then subscribe using the rate card and cadence. Monthly invoicing on the 20th is only an example. Omitting the rate card version uses its live version (L247–325).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 showed Customer v1 address validation and already explained how to obtain the associated Customer ID for a customer-configured Account because rate card cadences exclude `customer_account` (L126–166, L188–190). December 29, 2026 retained those instructions and added `2025-11-17.preview` Accounts v2 examples for requesting `automatic_indirect_tax` and checking validation status on creation or validating immediately on update (L128–245, L267–269). The bill settings, cadence and subscription examples moved from `2026-10-28.preview` (November 7 L192–246) to `2026-12-16.preview` (December 29 L271–325). Their request bodies and the live rate card version default stayed the same. The examples establish documentation changes only.

Approved in the independent source review.

## S4609 · Specify product tax codes and tax behavior

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-products-prices-tax-codes-tax-behavior.md` → `raw/stripe-tax-products-prices-tax-codes-tax-behavior-2026-12-29.md`.

**For Specify product tax codes and tax behavior, what is the concrete task and what limits, prerequisites or decision points affect it?**

To configure automatic tax calculation, assign `tax_code` to a Product or inline `price_data.product_data`, or rely on the Dashboard product preset. For subscription shipping, the guide suggests a shipping line item with the shipping code. In Checkout payment mode, set a shipping-rate code or use the shipping preset (December 29, 2026, L13–15, L27–38, L102–130). Set `tax_behavior` on the Price or provide a Dashboard default. Automatic adds tax for USD and CAD and includes it for other currencies. Choose the appropriate Price and currency configuration for each market because customer location and jurisdiction cannot select the behavior. Explicit `inclusive` or `exclusive` settings on Prices or currency options cannot be changed through the API (L42–62, L70–84).

PASS · Q1 covers Product and inline product tax codes, shipping codes and Price tax behavior. The December 29, 2026 guide supports the preset fallbacks, subscription shipping line item and Checkout payment-mode shipping rate (L13–15, L27–38, L102–130). It requires Price tax behavior or a Dashboard default, distinguishes currencies under Automatic, excludes location-based selection and prohibits API changes to explicit inclusive or exclusive settings on Prices and currency options (L42–62, L70–84).

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described explicit `inclusive` and `exclusive` settings on Prices and currency options as unchangeable without naming a channel. December 29, 2026 specified that the restriction applies through the API. Neither passage establishes that Dashboard edits are possible (both L62, L70). December also noted that receipts might omit inclusive tax itemization and substituted `txcd_10000000` for `{{TAXCODE_ID}}` in Product, one-time hosted Checkout and shipping-rate examples (both L57–58, L110, L122, L140). These examples establish no new code requirement. Both captures retained the Price-or-default requirement, Automatic’s exclusive treatment for USD and CAD and inclusive treatment for other currencies, and the exclusion of location-based behavior selection (L42–44, L56–60).

PASS · Q2 correctly distinguishes the November 7, 2026 unrestricted wording from the December 29, 2026 API-specific restriction. Neither capture establishes that Dashboard edits are possible (both L62, L70). December added possible receipt non-itemization and replaced the placeholder with `txcd_10000000` in three examples without establishing a new code requirement (both L57–58, L110, L122, L140). The Price-or-default requirement, currency rules, pricing examples and exclusion of location-based selection remained unchanged (both L42–44, L56–60).

## S4616 · Set up Stripe Tax

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-set-up.md` → `raw/stripe-tax-set-up-2026-12-29.md`.

**For Set up Stripe Tax, what is the concrete task and what limits, prerequisites or decision points affect it?**

To calculate and collect tax automatically, merchants need a Stripe account and activated Tax. API integrations also need a secret or restricted key. Platforms and marketplaces are directed to the Connect guide. Review every agent write before execution and test the result in a sandbox before live payments (December 29, 2026 L9–23). Confirm the head office, product codes and price defaults. Use the preset shipping tax code if you sell physical goods and want to tax shipping fees. Register with the local authority before collecting and add the registration in Stripe. Without registration in the customer’s location, calculated tax is zero (L33–67). Dashboard activation covers new Dashboard invoices, subscriptions and payment links. For API creation, set `automatic_tax.enabled=true` on each of those objects or Checkout Session, including one-time and subscription Checkout, using a server-side restricted key with relevant write access. Update existing invoices, subscriptions and payment links individually. Custom `PaymentIntent` flows use the Tax API to calculate and record tax (L73–105).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described Dashboard and API configuration and product classification for tax rates (L9–11, L33–39). December 29, 2026 adds optional Stripe MCP assistance with settings, registrations, tax code searches and threshold monitoring, plus CLI checks. It instructs readers to review every write before the client runs it and test in a sandbox before live payments. It also explains that the same item can be taxable in one jurisdiction and exempt in another (L9–17, L39–45). Both captures retain the preset shipping code instruction for merchants selling physical goods who want to tax shipping fees (November 7 L41, December 29 L47). Both require local registration before collection, leave existing invoices, subscriptions and payment links unchanged on activation, and direct custom `PaymentIntent` flows to the Tax API. The invoice creation link changed without changing `automatic_tax.enabled=true` (November 7 L57–99, December 29 L63–105).

Approved in the independent source review.

## S4603 · Stripe Tax with PaymentIntents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-payment-intent.md` → `raw/stripe-tax-payment-intent-2026-12-29.md`.

**For Stripe Tax with PaymentIntents, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs custom PaymentIntents integrations to add Dashboard registrations where the business is registered to collect tax, calculate tax on the server and set the PaymentIntent `amount` to `amount_total`. Each calculation call incurs a fee, and address minimums vary by country (L20–22, L64–83, L165–172). With Basic, attach the calculation so Stripe records the tax transaction on payment success and uses flat-amount reversals on refunds. With Custom, create tax transactions manually and control reversals by line item (L15–16, L192–197). Sandbox results can be outdated, with a limit of 1,000 calculations per day and higher limits available by contacting support (L199–203).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, readers chose Simplified or Custom under the integration guidance and found sandbox instructions under “Testing” (L15–16, L196–199, L213–214). On December 29, 2026, the same links were labeled Basic Stripe Tax API and Custom Stripe Tax API, and the heading became “Test your integration” (L15–16, L196–199, L213–214). Both captures instructed readers to use `amount_total` for the PaymentIntent amount. Attaching the calculation still let Stripe record a tax transaction on payment success and record tax reversals on refunds using flat-amount distribution, while Custom retained manual recording and line-item reversal control (both dates L15–16, L165–172, L196–197).

Approved in the independent source review.

## S4588 · File with Stripe in the US

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-file-with-stripe.md` → `raw/stripe-tax-file-with-stripe-2026-12-29.md`.

**For File with Stripe in the US, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide covers automated filing through TaxJar in all 46 US locations with state-level sales and use tax. Merchants need Stripe Tax setup, added registrations, Tax Complete, a US-based bank account and state-specific information. Select the location under **Locations > Collecting and filing** and submit the application. Existing TaxJar account holders go to TaxJar Support. Keep funds available for remittance and check whether a debit blocker requires ACH originator IDs. The first period depends on submission date, filing frequency and state deadlines. **Automatic filing** confirms enrollment after TaxJar review (L15–22, L28–39, L43–62). Review totals and transactions by location and period. Stripe includes only transactions with automatic tax enabled and excludes unmigrated subscriptions. The guide also directs CSV imports for additional platform sales without explaining how the rule applies to imports (L68–80, L96–101). If accurate, no further action is needed. Otherwise submit **Request changes** before 6 pm ET on the 6th. Processing can begin as early as the 7th and a separate email confirms completion (L121–125).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide directed readers to `billing/taxes/migration.md` for existing subscriptions (L101). The December 29, 2026 guide directs them to `tax/subscriptions/update.md` (L101). Both exclude unmigrated subscriptions under the same automatic tax rule (both L96–101). Both also say merchants with a debit blocker may need to add ACH originator IDs and merchants receiving a state filing-frequency change notice should send a copy to TaxJar Support (both L43, L50). December rephrased those instructions without adding a requirement. The change-request cutoff remained before 6 pm ET on the 6th, with processing possible as early as the 7th (both L121–123).

Approved in the independent source review.

## S4589 · File taxes outside the US

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-file-with-stripe-outside-us.md` → `raw/stripe-tax-file-with-stripe-outside-us-2026-12-29.md`.

**For File taxes outside the US, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide describes how eligible non-residents can apply for Canadian simplified GST/HST filing and businesses without an EU establishment or fixed establishment can apply for Irish Non-Union OSS filing for services to non-taxable persons in the EU. Merchants must set up Stripe Tax, add registrations, subscribe to Tax Complete and obtain Stripe’s acceptance and confirmation of the first supported period. Neither scheme covers periods before registration takes effect (L11–26, L42–46, L64–72, L93–102). Organizations with multiple Stripe accounts must contact support before Irish OSS enrollment to confirm coverage and how to include all qualifying transactions. Stripe Tax doesn’t automatically consolidate them, and CSV imports are only for external transactions (L40, L93). Merchants must review quarterly filings by Stripe’s earlier email deadline and pay the authority directly after submission. The standard filing and payment deadline is the last day of the following month, with a Canadian next-business-day exception for weekends and CRA-recognized holidays. Merchants retain statutory liability (L48–60, L76–87, L106–115, L129).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Irish Non-Union OSS setup instructions listed registration details without explaining how to handle multiple Stripe accounts in an organization (L34–42). On December 29, 2026, the guide explicitly said Stripe Tax doesn’t automatically combine those accounts’ transactions into one Irish OSS return. Merchants must contact support before enrollment to confirm whether Stripe can support their setup and how to include all relevant transactions. CSV imports cover only external transactions and mustn’t be used to modify Stripe-processed transactions (L34–44). Both captures required registered businesses to report all in-scope OSS supplies and retained Stripe’s application acceptance, quarterly review and direct merchant payment requirements (November 7 L44–58, L91, December 29 L46–60, L93).

Approved in the independent source review.

## S4644 · Tax customizations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-tax-customizations.md` → `raw/stripe-tax-tax-customizations-2026-12-29.md`.

**For Tax customizations, what is the concrete task and what limits, prerequisites or decision points affect it?**

Businesses can enable custom rules in Stripe Tax settings and use the Dashboard to override a product tax code’s taxability or rate in a supported jurisdiction where they are registered. The December 29, 2026 guide recommends testing the first rule in a sandbox. Select the code, location, tax type and behavior, then create the rule for immediate or scheduled effect. US statewide rules covering all jurisdictions cannot use custom rates, and business-location tax codes require a rule for that location (L19–49, L116–117). Businesses maintain overrides, while Stripe updates standard rates. Changing the code, location or rate requires archiving and replacing the rule. Archiving is irreversible and restores defaults (L42–43, L60–76). More specific rules prevail. Rules cannot override exemptions, cross-border zero-rating or reverse charge, unsupported locations, tiers, thresholds or taxable basis, and cannot apply to ticket sales. TaxJar ignores them when recalculating tax for filing (L89–126). Connect eligibility covers marketplaces responsible for collecting and remitting taxes for connected accounts and tax-liable connected accounts with Dashboard access. Software platforms can create rules through individual connected account Dashboards, with no platform-wide rule for all accounts (L128–143).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe excluded transactions containing customizations from US-specific location reports and summarized reports (L87). On December 29, 2026, Stripe documented that location reports include affected data, while some reports exclude it, including every report for periods before January 1, 2026. The revised passage does not establish whether summarized reports for later periods include that data (L87). Both guides retain business responsibility for overridden taxability and custom rates, automatic standard-rate updates and TaxJar’s exclusion of customizations from filing recalculations (November 7 and December 29, L42–43, L60, L126).

Approved in the independent source review.

## S4605 · Basic Stripe Tax API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-payment-intent-simplified.md` → `raw/stripe-tax-payment-intent-simplified-2026-12-29.md`.

**For Basic Stripe Tax API, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the basic Stripe Tax API to have Stripe record tax after a correctly linked PaymentIntent reaches `succeeded` and reverse tax by flat amount for API or Dashboard refunds. Without an active registration in the customer’s jurisdiction, tax is zero. On your server, set `hooks.inputs.tax.calculation` to the calculation ID and `amount` to `tax_calculation.amount_total`. Metadata alone is insufficient. For an existing Payment Element integration, update before confirmation and display the total. Recalculate and refresh both fields and the displayed total when the cart or address changes (2026-12-29 L17–20, L79–81, L108–113). Link through Create, Update, Confirm or Capture before `succeeded`. Only the first successful payment sharing a calculation counts. Avoid duplicate recording and reversal calls, keep the signature-verified fulfillment webhook and account for capture differences and disputes yourself (L92–104, L115, L123–128). Create both objects on the liable Connect account even when using `on_behalf_of`. Choose the custom integration for destination charges with connected-account liability, line-item reversals or control over recording time (L17–18, L132–134).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the basic PaymentIntents guide showed the calculation hook in curl, required the calculated total and explained that Stripe would not recalculate tax or update the payment amount (L79–88, L119–124). On 2026-12-29, it explicitly directed the server to set `hooks.inputs.tax.calculation` and `amount`, explained why metadata alone is insufficient and told existing Payment Element users to update before confirmation, then recalculate and refresh both fields and the displayed total if the cart or address changes (L79–89, L123–128). It added guidance to avoid duplicate tax recording and refund reversals while keeping the fulfillment webhook and verifying its signature (L115). Both dates retained the `succeeded` cutoff, one tax transaction per calculation, automatic recording after success, flat-amount refund reversals and the liable-account rule for Connect (2026-11-07 L101–111, L128–130 and 2026-12-29 L103–113, L132–134).

Approved in the independent source review.

## S4577 · Adaptive Pricing and Stripe Tax

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-calculating-adaptive-pricing.md` → `raw/stripe-tax-calculating-adaptive-pricing-2026-12-29.md`.

**For Adaptive Pricing and Stripe Tax, what is the concrete task and what limits, prerequisites or decision points affect it?**

When you price a product in your integration currency, Stripe Tax assesses indirect tax on that original price at transaction creation and excludes the conversion fee. Adaptive Pricing converts the price and tax for display, and the customer can pay in either currency. The guide excludes 1099-K reporting (December 29, 2026, L9–22, L110–116). With `defaults.tax_behavior` set to `inferred_by_currency`, the original `Price` currency determines tax inclusion (L130–143). For filing, follow the taxing jurisdiction. The German VAT example requires local tax authority or European Central Bank rates, while the New York sales tax example keeps USD filing despite EUR payment (L26–30, L66–72, L108). Stripe Tax uses the original `Price` currency and amount for refund reversals. Account for conversion and rounding when reconciling presentment-currency receipts (L118–128).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 German tax-exclusive example showed 17.90 EUR in VAT and 112.66 EUR payable (L38–48). The December 29, 2026 example corrected these to 18.00 EUR and 112.76 EUR (L38–48). Both used a 100 USD product, 19 USD in VAT and a display rate of 0.9476 EUR per USD including the conversion fee. Both kept the filing amount at 17.48 EUR using 0.92 EUR per USD and required local tax authority or European Central Bank rates for VAT reporting (November 7 and December 29, L26–30, L38–48, L68). The correction changes the displayed example amounts without changing the filing instructions.

Approved in the independent source review.

## S4576 · Calculate tax

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-calculating.md` → `raw/stripe-tax-calculating-2026-12-29.md`.

**For Calculate tax, what is the concrete task and what limits, prerequisites or decision points affect it?**

To calculate sales tax, VAT or GST, Stripe Tax considers the seller, customer and performance locations, product type, customer status and possible reverse charges. The December 29, 2026 guide says the business needs an active registration in the applicable jurisdiction and reports zero tax without registration in the customer’s location (L9–20). For shipped goods, origin or destination rules can apply depending on the jurisdictions, product and border crossing. Businesses shipping from somewhere other than headquarters can specify the actual origin only through the Stripe Tax API (L28–38, L49–51). A supplied performance location determines where physical goods, services and events are taxed. Some codes require it, digital product codes exclude it and an unrecognized address causes an error (L55–63).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described one customer destination, the usual head-office origin and the API-only option to specify another shipping origin (L28–36). December 29, 2026 retained those rules (L28–32, L49–51) and added four examples for physical goods (`txcd_99999999`) shipped from headquarters to individuals with applicable business registrations. For a French seller shipping to Germany, the small seller option placed tax in France and Union OSS registration placed it in Germany. For a Columbus, Ohio seller, tax applied in Columbus for delivery to Cincinnati and in Pittsburgh for delivery to Pittsburgh, Pennsylvania (L34–45). The examples clarify sourcing without establishing a change in Stripe’s calculation behavior.

Approved in the independent source review.

## S0777 · Create a Calculation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-api-tax-calculations-create.md` → `raw/stripe-api-tax-calculations-create-2026-12-29.md`.

**What exact operation does Create a Calculation document and what scope or prerequisite matters to a caller?**

Call `POST /v1/tax/calculations` with a supported lowercase three-letter ISO `currency`, `line_items` and either an existing `customer` ID or `customer_details`. Stripe copies the specified customer’s address and tax IDs into `customer_details`. Callers can submit up to 100 items, or 1,000 with an increased account limit. Success returns a Tax `Calculation` with the first 100 input items if `line_items` is expanded. Failure returns an error, for example for an invalid customer address. Both `2026-12-16.endive` examples expand the items and show test-mode results (December 29, 2026, lines 7, 16–30, 77, 124–138, 185, 210–220, 233).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, optional `tax_date` was an integer timestamp without an explicit unit or time-zone rule, and the return description listed the first 100 items without an expansion condition (lines 228–229, 233). On December 29, 2026, the reference specifies seconds since the Unix epoch and interpretation in each taxing jurisdiction’s time zone. Send Unix seconds and expand `line_items` to include the first 100 input items (lines 228–229, 233). Both captures allow up to 31 days in either direction and warn that future rules and rates are not guaranteed because Stripe has no fixed deployment lead time (both line 229). Both already showed expansion in the examples (lines 30, 138). The documentation changes do not establish a runtime rollout.

Approved in the independent source review.

## S4624 · Specify tax codes and behavior on rate cards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior.md` → `raw/stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-12-29.md`.

**For Specify tax codes and behavior on rate cards, what is the concrete task and what limits, prerequisites or decision points affect it?**

For an existing Billing Meters integration, set each rate card item’s product tax code so Stripe Tax applies the relevant tax rules. Stripe recommends Metronome for new integrations, including adding usage pricing to existing flat-rate subscriptions. Billing Meters reconciles usage at invoice time, so customers can exceed prepaid balances mid-cycle (December 29, 2026, L11–24). Set the code in the item’s **Advanced settings** or rely on the Dashboard preset. Use a General code if no specific code fits (L28–49). Specify `tax_behavior` on the card or set a Dashboard default. The card overrides the default. **Automatic** adds tax for USD and CAD and includes it for other currencies, including with multi-currency Prices (L87–101). The `2026-12-16.preview` examples use an exclusive USD card and show a billable item ID for the automatic rule without explaining how to obtain that ID from the preceding request (L52–83, L103–114).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Billing Meters rate cards, the November 7, 2026 API examples used `2026-10-28.preview` and the path placeholder `{{RATECARD_ID}}` (L59, L70–72, L78, L106). On December 29, 2026 they used `2026-12-16.preview` and `{{RATE_CARD_ID}}` (L59, L70–72, L78, L106). The December definition adds that receipts might omit inclusive tax itemization (November L96, December L96). Both guides recommend Metronome for new integrations, use the preset when a tax code is omitted and require either card-level tax behavior or a Dashboard default. In both, the card overrides the default and **Automatic** selects exclusive tax for USD and CAD and inclusive tax for all other currencies (both dates L11–24, L34, L87–95, L99–114). The example edits establish no change to those configuration rules.

Approved in the independent source review.

## S4586 · Tax for digital products

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-digital-products.md` → `raw/stripe-tax-digital-products-2026-12-29.md`.

**For Tax for digital products, what is the concrete task and what limits, prerequisites or decision points affect it?**

For digital product sales in supported countries, sellers should set up Stripe Tax and registrations, monitor sales thresholds, assign codes matching delivery, access rights, customer type and use, and file through Stripe or its partners (December 29, 2026, L9–17, L36–43). Reader payments use the customer’s location, typically the billing address, and digital goods codes don’t support `performance_location` (L45–49). For US sales, avoid `txcd_10000000` and review covered California software sales ahead of January 1, 2027 (L53–65). For EU VAT, use domestic registration for sales within the seller’s EU country of establishment and One Stop Shop for cross-border sales to other EU countries. EU businesses select their home country for OSS, while businesses outside the EU can select any EU country (L67–72). Cross-border digital sales to business customers outside the US often qualify for reverse charge. Sellers must collect the customer’s tax ID to apply it (L74–76).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described state differences without a California preparation step (L53–61). December 29, 2026 directs sellers with covered California software sales to review product classifications, prices, registrations, customer addresses and sales flows for the January 1, 2027 software tax changes (L53–55). Both captures distinguish delivery method, intended use and access duration, recommend the most specific matching product tax code and warn against `txcd_10000000` for US sales because calculations might be incorrect (November 7 L55–61, December 29 L57–63).

Approved in the independent source review.

## S4614 · Choose which Stripe Tax report to use

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-reports-choosing-a-report.md` → `raw/stripe-tax-reports-choosing-a-report-2026-12-29.md`.

**For Choose which Stripe Tax report to use, what is the concrete task and what limits, prerequisites or decision points affect it?**

Businesses preparing filings, working with advisers or reconciling tax data can choose a worldwide itemized CSV for one row per line item per jurisdiction or a worldwide summarized export for one row per jurisdiction. Use **Quick actions** > **Export transactions** for either and exclude non-taxable transactions from the itemized report before comparing totals. Businesses using Stripe to file on their behalf need not use these reports directly (December 29, 2026, L9–24, L28–38, L46–54).

For an active US or Canadian registration, select the filing frequency and period in the location’s Dashboard report. It has no download, API access or scheduling. The guide includes reversals in the period they occur and data affected by tax customizations, but some reports, including all periods before January 1, 2026, follow previous behavior (L58–75). It explicitly includes imports despite also excluding outside-Stripe transactions. Review gross-adjustment warnings against itemized imported records and check credits, prepayments, purchase use tax and outside sales before filing (L76–77).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide said location reports excluded imports and directed businesses to itemized or summarized reports for imported records (L73–74). On December 29, 2026, it said location reports included imports, identified potential conflicts with Stripe’s taxability determination and directed readers to review gross-adjusted amounts using warnings and itemized imported data. The broader exclusion of outside-Stripe transactions remained unresolved (L76–77).

December added report navigation and described location reports counting reversals when they occur and including data affected by tax customizations. Some reports, including all periods before January 1, 2026, follow previous behavior (November L16–23, L57–61, December L16–24, L58–64). Both captures restricted location reports to Dashboard viewing in the US and Canada and instructed readers to exclude non-taxable transactions from itemized data when comparing summarized totals (November L53, L69–72, December L54, L72–75).

Approved in the independent source review.

## S4206 · Wero payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wero.md` → `wiki/sources/source-stripe-wero.md` → `raw/stripe-payments-wero-2026-12-29.md`.

**For Wero payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a single-use B2C payment, enable Wero in Stripe’s payment method settings or configure it manually. The December 29, 2026 guide marks all 30 listed account countries as preview, requires settlement in a supported currency and describes immediate activation subject to review. B2B and payment facilitators processing for sub-merchants are excluded even though Connect is supported (lines 9–40, 148–152, 175–179). Customers in BE, DE, FR, LU or NL can pay EUR 0.50–100,000.00, including cross-border. Manual and partial capture are supported, recurring payments and multicapture are excluded (lines 42–67). Customers scan a desktop QR code or select an app on mobile, then authorize in Wero or a Wero-enabled banking app. Wero confirms immediately after authorization and the customer returns to see the payment result. Standard payout timing applies separately (lines 13–14, 153–165).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 the guide gave a bank-dependent maximum, marked disputes unsupported, described the listed businesses as prohibited or restricted and presented a QR-code flow typically completing in under 10 seconds (lines 41–43, 114–116, 122–143). On December 29, 2026 it specifies B2C only, marks each listed account country as preview, prohibits those business categories and gives a EUR 100,000.00 maximum. It distinguishes desktop QR scanning from mobile app selection and describes immediate confirmation after authorization (lines 17–52, 153–165). Full and partial disputes depend on the customer’s bank. Each dispute requires separate handling, with one evidence submission per stage and no appeal after a loss (lines 75–77, 94–102, 114–124). Both captures list the same 30 account countries and five customer markets, EUR 0.50 minimum, manual capture, no recurring payments and refunds up to 730 days after payment. December adds that submitted refunds cannot be canceled and failed refunds require another refund method (November lines 13–31, 45–86, 118–124 and December lines 18–19, 38–54, 63–90).

Approved in the independent source review.

## S4630 · Tax in Asia Pacific

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-asia-pacific.md` → `raw/stripe-tax-supported-countries-asia-pacific-2026-12-29.md`.

**For Tax in Asia Pacific, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide helps sellers determine where Stripe Tax can calculate and collect APAC tax and how to export completed transactions. Businesses based in Australia, Hong Kong, Japan, New Zealand, Singapore and the United Arab Emirates can collect tax, with domestic and cross-border calculation across assigned product tax codes in those markets. Other supported APAC countries require remote sellers with no physical presence there and limit calculation to their digital products (L23, L39). Check local registration rules because Stripe monitors thresholds only outside the seller’s home country. After registering with the country, add the registration in Dashboard Locations to start collecting there (L27–31). Cross-border digital sales to businesses may qualify for reverse charge, in which case the seller invoices the customer to calculate the tax. Stripe zero-rates physical exports but does not calculate possible destination taxes or customs duties (L58–60). Start itemized or summarized exports from Dashboard Tax → Quick actions → Export transactions. Sellers remain responsible for filing and remittance even with filing partners (L64–75).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide directed sellers to Dashboard Locations for completed tax transaction reports (L66). On December 29, 2026, it directed them to Dashboard Tax → Quick actions → Export transactions for itemized or summarized exports and linked to the remaining download steps and report selection guidance (L66–73). Both captures kept Locations for adding registrations after local registration and retained the restriction to remote sellers without physical presence and digital-product calculation in supported APAC countries outside the six named markets (both dates, L23, L31, L39). The December wording separates product tax codes from domestic and cross-border coverage without documenting broader eligibility. Filing and remittance remained the seller’s responsibility (November 7, L68, December 29, L75).

Approved in the independent source review.

## S0823 · The Tax Rate object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-api-tax-rates-object.md` → `raw/stripe-api-tax-rates-object-2026-12-29.md`.

**What exact operation does The Tax Rate object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference defines the `tax_rate` response object without specifying a request operation. Callers checking whether they can apply a rate should read `active`, which defaults to `true`. A false value bars new applications and Checkout Sessions while preserving use on subscriptions and invoices that already have the rate (lines 28–37). The example shows a non-live, exclusive rate of 16%, while the schema also covers inclusive and fixed-amount rates (lines 9–26, 54–58, 82–89).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `livemode` mapped live to `true` and test to `false`, and only Stripe Tax rates were documented as having `rate_type` (lines 73–74, 82–89). On December 29, 2026, read `false` as any non-live environment, including a sandbox. Expect `percentage` for rates created outside Stripe Tax. Stripe Tax rates retain the `flat_amount` and `percentage` options and can have `null` when no tax applies to the location (lines 73–74, 82–89). These captures document field semantics without establishing a rollout date.

Approved in the independent source review.

## S4632 · Tax in Canada

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-canada.md` → `raw/stripe-tax-supported-countries-canada-2026-12-29.md`.

**For Tax in Canada, what is the concrete task and what limits, prerequisites or decision points affect it?**

For sales into Canada, check provincial registration rules, register with the relevant authority and add the registration in Dashboard Locations to begin collection. Stripe monitors thresholds only for sales outside the business’s home country (December 29, 2026, L9–23). Map products to supported tax codes and check whether coverage includes all sales or only remote sellers whose Stripe origin country differs from their registration country. Stripe zero-rates physical exports and does not calculate possible destination taxes or customs duties (L31–46). Stripe can file only simplified GST/HST returns for eligible non-residents registered under that regime. The business remains responsible for accurate returns and tax payment (L50–65).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 directed businesses to Locations for completed transaction reports (L54). December 29, 2026 directs businesses to Dashboard Tax → Quick actions → Export transactions for itemized or summarized exports (L54–59). For GST/HST registrations and provincial registrations in British Columbia, Manitoba, Saskatchewan and Quebec, it specifies Locations → Collecting and filing → View report in the Tax report column (L61–63). Both guides limit threshold monitoring to sales outside the business’s home country and Stripe filing to eligible non-residents registered under Canada’s simplified GST/HST regime. Businesses retain responsibility for return accuracy and tax payment (November 7, L23, L50, L54 and December 29, L23, L50, L65).

Approved in the independent source review.

## S4638 · Tax in Latin America and the Caribbean

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-latin-america-and-caribbean.md` → `raw/stripe-tax-supported-countries-latin-america-and-caribbean-2026-12-29.md`.

**For Tax in Latin America and the Caribbean, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the December 29, 2026 guide to decide whether Stripe Tax can calculate and collect tax on a regional sale. Stripe can collect for Mexico-based businesses and calculate domestic and cross-border sales in Mexico for any assigned product tax code. In other listed countries, collection requires a seller without local physical presence and calculation covers only digital products sold by remote sellers (L9–11, L27). Brazil expected non-resident sellers of digital services to Brazilian customers to register and collect CBS and IBS in 2027, but implementation rules and timelines were unpublished. Stripe Tax would calculate those taxes only once the obligation took effect and government systems were fully operational (L13). Registration rules vary by country, and Stripe monitors thresholds only outside the business’s home country. Register locally, then add the registration in Dashboard Locations to start collection. The seller remains responsible for filing and remittance (L17–21, L62).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described regional seller eligibility without addressing Brazil’s CBS and IBS and directed readers to Locations for completed transaction reports (L9–15, L51). December 29, 2026 added an expected 2027 registration and collection obligation for sellers without a physical presence in Brazil selling digital services to Brazilian customers. Rules and timelines were unpublished, and Stripe Tax calculation depended on both the obligation taking effect and government systems becoming fully operational (L13). The December guide directs readers to Dashboard Tax → Quick actions → Export transactions for itemized or summarized exports (L53–60). Both captures retain Mexico’s broader product coverage, the remote seller and digital product limits elsewhere, Locations for adding registrations after local registration, and seller responsibility for filing and remittance (November 7 L11, L19, L25, L53 and December 29 L11, L21, L27, L62).

Approved in the independent source review.

## S4634 · Tax in Europe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-europe.md` → `raw/stripe-tax-supported-countries-europe-2026-12-29.md`.

**For Tax in Europe, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide helps businesses determine which non-EU European sales Stripe Tax can cover, start collection and export completed tax transactions. In Norway, Switzerland, Liechtenstein and the United Kingdom, locally based businesses can collect tax, and calculation covers domestic and cross-border sales across assigned product tax codes. In other supported countries in the region, collection requires a remote seller with no physical presence there, and calculation is limited to digital products sold by remote sellers, identified by product tax code (L7–11, L25–27). Check country-specific registration rules because Stripe monitors thresholds only for sales outside the business’s home country. After registering with the country, add the registration in Dashboard **Locations** to start collection there (L15–19). For itemized or summarized exports, open **Tax** > **Quick actions** > **Export transactions** and follow the linked download instructions (L50–57).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide sent businesses to Dashboard **Locations** for completed tax transaction reports (L50). The December 29, 2026 guide directs them to **Tax** > **Quick actions** > **Export transactions** for itemized or summarized exports and links to the remaining steps and report selection guidance (L50–57). Both guides still directed businesses to add country registrations in **Locations** before collecting there (L19 in both). December split the product tax code wording into two sentences but retained domestic and cross-border coverage in Norway, Switzerland, Liechtenstein and the United Kingdom. In other supported non-EU European countries, collection still required remote sellers without local physical presence, and calculation remained limited to their digital products (November 7 and December 29, L11, L27).

Approved in the independent source review.

## S4628 · Tax in Africa

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-africa.md` → `raw/stripe-tax-supported-countries-africa-2026-12-29.md`.

**For Tax in Africa, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide limits collection in supported African countries to remote sellers with no physical presence in Africa. Stripe monitors thresholds only for sales outside the seller’s home country. Verify local requirements with the government, register where required and add the registration in Dashboard Locations to start collection (L9–21). South Africa allows any assigned product tax code, while other supported countries cover only remote sellers’ digital products. Domestic transactions and physical goods exports are excluded. Cross-border digital sales to businesses may qualify for reverse charge, with the seller providing an invoice so the customer can calculate the tax (L25–31, L47–53). Download completed transaction exports through Dashboard Tax → Quick actions → Export transactions. The seller must file and remit the tax (L57–66).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, sellers were directed to Locations for completed transaction reports (L57). On December 29, 2026, the guide directed them to Dashboard Tax → Quick actions → Export transactions for itemized or summarized exports and linked further download and selection guidance (L57–64). Both captures retained the remote seller requirement, registration through the country followed by adding the registration in Locations, and the same country and transaction limits (both L9–21, L25–31, L53). Although December’s introduction added registration and filing to its description of Stripe Tax (both L7), both guides explicitly assigned filing and remittance to the seller and said Stripe did not file on the seller’s behalf (November L59, December L66).

Approved in the independent source review.

## S0780 · The Tax Calculation object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-api-tax-calculations-object.md` → `raw/stripe-api-tax-calculations-object-2026-12-29.md`.

**What exact operation does The Tax Calculation object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference defines the `tax.calculation` result and its after-tax total in the smallest currency unit (lines 96–100). Stripe Tax interprets `tax_date` as Unix epoch seconds in each taxing jurisdiction’s timezone to select rules and rates. Callers can use dates up to 31 days in either direction, but future rules and rates are uncertain because Stripe has no fixed deployment window (lines 135–136). The example shows a non-live object (line 51).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `tax_date` had no stated unit or timezone treatment, and `livemode` described live and test objects (lines 117–118, 135–136). On December 29, 2026, Stripe clarified that callers should use Unix epoch seconds, account for each jurisdiction’s local timezone when interpreting tax rules and rates, and read `livemode: false` as non-live, including sandbox objects (lines 117–118, 135–136). Both captures allow up to 31 days in the past or future and warn that future rules and rates can differ. The wording does not establish a runtime change.

Approved in the independent source review.

## S0804 · The Tax Transaction object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-api-tax-transactions-object.md` → `raw/stripe-api-tax-transactions-object-2026-12-29.md`.

**What exact operation does The Tax Transaction object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference describes how to read a `tax.transaction`. It documents no creation or reversal request. `type=transaction` represents a customer sale or order, while `type=reversal` represents a full or partial reversal of an earlier transaction and `reversal` describes what was reversed (L80–81, L110–111, L122–129). Callers must request `line_items` with `expand` to include itemized tax collected or refunded (L95–96). The example shows only a non-live sale (L52–56, L70–71).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `tax_date` selected the applicable rules and rates without an explicit unit or time zone. On December 29, 2026, Stripe specified seconds since the Unix epoch and interpretation in each taxing jurisdiction’s time zone. Use Unix seconds and account for local date boundaries. Both captures allow up to 31 days in either direction and warn that future rules and rates are not guaranteed (both L119–120). November described `livemode=false` for test mode. December explicitly includes sandbox objects, so treat `false` as non-live without assuming a particular environment (both L98–99). These clarifications do not establish a runtime change or rollout date.

Approved in the independent source review.

## S4623 · Specify tax codes and behavior on pricing plans

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-subscriptions-pricing-plans-tax-codes-behavior.md` → `raw/stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-12-29.md`.

**For Specify tax codes and behavior on pricing plans, what is the concrete task and what limits, prerequisites or decision points affect it?**

For basic usage-based billing, Stripe recommends Metronome unless you’re maintaining an existing Billing Meters integration. For Billing Meters pricing plans, assign product tax codes to apply rates and taxability rules. Use a General code if none fits specifically. Stripe Tax uses the Dashboard preset when the rate card omits `tax_code` (December 29, 2026, L9–25). To enable automatic tax, configure Billing Settings. The `2026-12-16.preview` examples associate `billable_item` with `tax_code`, set `calculation.tax.type` to `automatic` and pass the bill settings ID as `settings.bill.id` on the billing cadence (L35–75). Set `tax_behavior` on the plan or a Dashboard default for all plans. `exclusive` adds tax to the subtotal and `inclusive` keeps the customer’s total fixed as rates vary (L79–83).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The Billing Meters pricing plan examples for automatic rules, bill settings and billing cadences changed their `Stripe-Version` header from `2026-10-28.preview` on November 7, 2026 (L40, L54, L67) to `2026-12-16.preview` on December 29, 2026 (L40, L54, L67). Both captures kept the same endpoints and request bodies and linked Billing Settings to `2025-08-27.preview` (both dates, L35–75). The examples establish no migration requirement or cross-version compatibility. Both dates retained the Metronome recommendation except for existing Billing Meters maintenance, the rate-card tax code fallback, threshold monitoring and the choice between plan-level tax behavior and a Dashboard default (L9, L19, L79–83).

Approved in the independent source review.

## S4579 · Collect tax with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-checkout.md` → `raw/stripe-tax-checkout-2026-12-29.md`.

**For Collect tax with Checkout, what is the concrete task and what limits, prerequisites or decision points affect it?**

Stripe Tax automatically calculates taxes on purchases and subscriptions during a Checkout Session. Confirm your Stripe Tax settings are complete, start with Accept a Payment if you haven’t integrated Checkout, and use the in-app Checkout Sessions guide for native mobile setup (December 29, 2026 L11–15). Choose a hosted or embedded full page for a prebuilt interface, Elements with the `Checkout Sessions API` for layout control, or Mobile Checkout Elements for tax calculation and display on iOS, Android or React Native. A separate guide covers customer tax IDs (L21–24). For digital product sellers, the guide attributes the transfer of global sales tax, VAT and GST liability to Stripe specifically to Managed Payments (L9).

PASS · Q1 covers automatic tax calculation for purchases and subscriptions during a Checkout Session. The answer correctly identifies the Stripe Tax settings check, conditional Checkout quickstart, native mobile starting guide, prebuilt page and Elements choices, mobile platforms and separate tax ID guidance. It correctly attributes the digital product liability transfer to Managed Payments. December 29, 2026 L9–15 and L21–24 support these claims.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide offered a Stripe-hosted page or embedded form for a prebuilt interface and Checkout elements for layout control (L19–20). On December 29, 2026, it described both prebuilt options as full pages, explicitly linked Elements to the `Checkout Sessions API`, and added native mobile setup and a Mobile Checkout Elements route for calculating and displaying tax on iOS, Android and React Native (L13, L21–23). These are documentation changes and do not establish a launch date. Both captures retained automatic calculation for purchases and subscriptions, the Checkout quickstart for new integrations, the Stripe Tax settings check, customer tax ID collection and the separate Managed Payments liability transfer for digital products (November 7 L9–13, L21, December 29 L9–15, L24).

PASS · Q2 covers changes to the Checkout tax integration guide. November 7, 2026 L19–21 described a hosted page or embedded form, Checkout elements and tax ID collection. December 29, 2026 L13 and L21–24 added native mobile guidance, described both prebuilt options as full pages and explicitly paired Elements with the Checkout Sessions API. Calculation scope, setup prerequisites, tax ID collection and the Managed Payments liability distinction remained unchanged, as shown by November 7 L9–13 and L21 and December 29 L9–15 and L24. The answer correctly avoids inferring a launch date.

## S0320 · List all events

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-api-events-list.md` → `raw/stripe-api-events-list-2026-12-29.md`.

**What does List all events cover for a v1 event consumer, and which restrictions or delivery assumptions matter?**

`GET /v1/events` lists up to 30 days of snapshot events for the requesting account. A platform’s list excludes connected-account events. To retrieve them, request as the connected account using `Stripe-Account`. Event data uses its creation-time `api_version` regardless of the current API version or `Stripe-Version` header (December 29, 2026, lines 7–15). `delivery_success=false` includes pending events as well as events that exhausted delivery attempts to a webhook endpoint. It neither establishes final failure nor requests redelivery (lines 87–88). Filter by `created` and optionally use either `type` with a name or `*` wildcard group, or `types` with up to 20 specific names. Object-ID cursors paginate results with `limit` from 1 to 100, default 10 (lines 84–85, 90–107).

PASS · Q1 covers GET /v1/events. The requesting account can list up to 30 days of snapshot events rendered using each event’s creation-time API version. Platforms must request connected-account events as the relevant account using Stripe-Account. The delivery_success=false filter includes pending and exhausted delivery attempts, so it does not establish final failure or request redelivery. The answer correctly describes creation-date filtering, mutually exclusive type and types filters, the 20-name maximum, object-ID cursors and the 1–100 limit with default 10. December 29, 2026, lines 7–15 and 82–107 support these distinctions.

**What changed in the December capture and what stayed the same? Cite both dated references and distinguish examples from requirements.**

November 7, 2026 (line 7) did not specify whose events `GET /v1/events` lists. December 29, 2026 (line 7) explicitly limits results to the requesting account and directs platforms to use `Stripe-Account` to request a connected account’s events as that account. Both retain the 30-day window and creation-time rendering independent of the request version. The curl example adds a trailing colon to the key argument and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive`. Both examples use `limit=3` and return a non-live `setup_intent.created` event with `api_version` `2019-02-19`. These are example values, not requirements (November 7 and December 29, lines 11–15, 27–30, 70–76). Filters, including pending and exhausted attempts under `delivery_success=false`, pagination and returns are unchanged (both dates, lines 82–107).

PASS · Q2 compares the same GET /v1/events operation across both captures. December 29 explicitly documents requesting-account scope and connected-account access where November 7 was silent. Both retain the 30-day window and creation-time rendering rule at line 7. The curl example adds a trailing colon to the key argument and changes the example Stripe-Version from 2026-10-28.endive to 2026-12-16.endive. Both retain limit=3 and the non-live setup_intent.created example with api_version 2019-02-19. These fixture values impose no documented requirement. November 7 and December 29, 2026, lines 11–15, 27–30 and 70–76 support the example comparison. Lines 18–107 are identical across both captures, including the response, delivery filters, pagination and returns.

## S0321 · The Event object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-api-events-object.md` → `raw/stripe-api-events-object-2026-12-29.md`.

**What does The Event object cover for a v1 event consumer, and which restrictions or delivery assumptions matter?**

For a v1 snapshot Event, Stripe fixes `data` at creation. The nullable `api_version` records the rendering version only for events created on or after October 31, 2014. `account` identifies the originating connected account and `context` supplies authentication context for fetching the event or related object. Both are nullable (December 29, 2026, lines 72–85). `livemode` is `false` outside live mode, including in a sandbox. `pending_webhooks` counts webhooks awaiting successful delivery and can include endpoints belonging to Connect platforms or apps with access to your account that your webhook endpoint and event destination lists omit. Check the event in Workbench for per-endpoint status. A 20x response illustrates successful delivery and does not establish that the receiving application completed processing (lines 87–91).

Approved in the independent source review.

**What changed in the December capture and what stayed the same? Cite both dated references and distinguish examples from requirements.**

On November 7, 2026, Stripe described `livemode` as `false` for test mode and counted pending webhook deliveries to URLs you specify (lines 87–91). On December 29, 2026, Stripe explicitly covers every non-live case, including sandboxes, and clarifies that the count can include deliveries to endpoints belonging to Connect platforms or apps with access to your account. These endpoints are absent from your account’s webhook endpoint and event destination lists. Stripe directs readers to the event in Workbench for individual delivery status (lines 87–91). Both captures retain immutable creation-time `data`, the October 31, 2014 cutoff for populating `api_version`, and separate nullable `account` and `context` fields (both dates, lines 72–79). The non-live `setup_intent.created` payload using `2019-02-19` and zero pending webhooks remains an example, not a required version or delivery state (both dates, lines 9–18 and 49–62).

Approved in the independent source review.
