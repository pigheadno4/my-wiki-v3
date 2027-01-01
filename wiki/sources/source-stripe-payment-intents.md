---
title: "Stripe PaymentIntents and SetupIntents Lifecycle"
type: source
date_ingested: 2026-04-19
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-intents/verifying-status"
raw_files:
  - "stripe-api-setup-intents-update-2026-12-29.md"
  - "stripe-api-setup-intents-create-2026-12-29.md"
  - "stripe-api-payment-intents-update-2026-12-29.md"
  - "stripe-api-payment-intents-retrieve-2026-12-29.md"
  - "stripe-api-payment-intents-create-2026-12-29.md"
  - "stripe-payments-payment-intents-verifying-status-2026-12-29.md"
  - "stripe-payments-payment-intents-verifying-status-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-add-card-on-file-usage-indicators-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-duplicate-reference-validation-for-india-pending-mandates-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-transfer-data-destination-payment-description-and-metadata-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-card-present-capture-method-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-cs-add-excluded-payment-method-types-pi-2026-11-07.md"
  - "stripe-api-setup-intents-cancel-2026-11-07.md"
  - "stripe-api-setup-intents-create-2026-11-07.md"
  - "stripe-api-setup-intents-retrieve-2026-11-07.md"
  - "stripe-api-setup-intents-update-2026-11-07.md"
  - "stripe-api-payment-intents-create-2026-11-07.md"
  - "stripe-api-payment-intents-retrieve-2026-11-07.md"
  - "stripe-api-payment-intents-update-2026-11-07.md"
  - "stripe-payments-paymentintents-lifecycle-2026-11-07.md"
  - "stripe-payments-setup-intents-2026-11-07.md"
  - "stripe-payments-payment-intents-2026-11-07.md"
  - "stripe-payments-payment-intents-asynchronous-capture-2026-11-07.md"
  - "stripe-payment-setup-intents-2025.md"
  - "stripe-payment-intents-api-2025.md"
  - "stripe-payment-status-updates-2025.md"
  - "stripe-async-capture-2025.md"
  - "stripe-setup-intents-api-2025.md"
tags: [stripe, payment-intents, setup-intents, lifecycle, 3ds, checkout-sessions]
---

## December 29, 2026 · Update a SetupIntent

Stripe’s December 29, 2026 Update reference explicitly lists `vipps` among the payment methods callers can exclude from an individual SetupIntent. `POST /v1/setup_intents/{id}` updates and returns an existing SetupIntent by its required ID.

- `allowed_payment_method_types` limits the methods Stripe considers offering. Use `excluded_payment_method_types` to exclude methods from this SetupIntent.
- Supply `payment_method` to attach an existing method, pass an empty string to clear the field to null, or supply `payment_method_data` to create and set a method. An empty metadata value removes the corresponding key. An empty `metadata` value removes all keys.
- With `customer` or `customer_account`, successful setup normally attaches the method to the specified Customer or Account. Methods attached to another owner of the corresponding type cannot be used. `attach_to_self` is limited to the in-context Stripe Account’s own money movement and cannot be `true` for Customer setup.
- The secret-key example updates only metadata. The non-live response remains in `requires_payment_method` with no latest attempt.

On November 7, 2026, Update listed `vipps` among allowed methods but omitted it from exclusions (lines 357–358 and 387–556). On December 29, 2026, Update lists it in both inputs, explicitly documenting how to exclude Vipps from a SetupIntent (lines 357–358, 387–388 and 549–550). The `shopeepay` description changed from Shopeepay to ShopeePay / SPayLater with the enum unchanged (both dates, lines 315–316). The cURL example added a trailing colon to the secret-key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 19–22). The required ID, method selection rules and ownership restrictions stayed the same (both dates, lines 66–70, 369–382 and 387–388). These edits establish no rollout date, account eligibility or minimum API version.

Evidence — [[raw/stripe-api-setup-intents-update-2026-12-29|Update a SetupIntent, December 29]] · December 29, 2026 lines 5–23, 25–62, 64–70 and 589–591 cover the operation, example prerequisites, secret-key request, non-live response, required ID and return value. Lines 69–367 and 387–559 list allowed and excluded methods. Lines 369–382 cover ownership and account restrictions. Lines 561–587 cover money movement directions, metadata clearing, payment method inputs and the 100-character configuration ID limit.

## December 29, 2026 · Create a SetupIntent

Stripe’s December 29, 2026 Create reference lists `nz_bank_account` for single-use mandates, `vipps` for exclusions and optional `radar_options` for configuring Radar. `POST /v1/setup_intents` creates and returns a SetupIntent to prepare a payment method for future charges.

- Attach a payment method and confirm to collect any required permissions. `confirm=true` attempts confirmation immediately and defaults to `false`. Only `confirm=true` permits `mandate_data` and `return_url`. Explicit request values override matching ConfirmationToken properties. Set `use_stripe_sdk=true` when confirming server-side and using Stripe.js, iOS or Android to handle next actions.
- With `customer` or `customer_account`, successful setup normally attaches the method to the specified Customer or Account. A method attached to another owner of the corresponding type cannot be used. `attach_to_self` is limited to the in-context Stripe Account’s own money movement and cannot be `true` for Customer setup.
- `allowed_payment_method_types` limits the methods Stripe considers offering. `excluded_payment_method_types` excludes methods from this SetupIntent. Enabling `automatic_payment_methods` selects compatible Dashboard-enabled methods.
- Populate `single_use` to generate a single-use mandate after successful setup for a listed method. `usage` defaults to `off_session` for off-session or mixed use. Use `on_session` for reuse only while the customer is in checkout.

On November 7, 2026, `nz_bank_account` appeared in the allowed and excluded lists but was absent from the single-use mandate list (lines 242–243, 484–485 and 599–602). On December 29, 2026, Stripe also lists it for `single_use`, retaining the successful-completion condition (lines 242–243, 484–485 and 605–608). November listed `vipps` as allowed but omitted it from exclusions (lines 350–351 and 391–560). December lists it in both inputs (lines 350–351, 391–393 and 553–554). December adds optional `radar_options` between `payment_method_options` and `return_url` (November lines 593–597, December lines 596–603). November described `on_behalf_of` as the account ID created for the SetupIntent (lines 579–580). December clarifies that it identifies the account for which the SetupIntent is created (lines 582–583). The `shopeepay` description changed from Shopeepay to ShopeePay / SPayLater with the enum unchanged (both dates, lines 308–309). The cURL example added a trailing colon to the secret-key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 14–17). Confirmation and ownership rules stayed the same (both dates, lines 362–386). These edits establish no rollout date, minimum API version or account eligibility.

Evidence — [[raw/stripe-api-setup-intents-create-2026-12-29|Create a SetupIntent, December 29]] · December 29, 2026 lines 5–58 and 622–624 cover creation, the secret-key example, its non-live response and the return value. Lines 62–360 and 391–563 list allowed and excluded methods. Lines 362–386 cover ownership, automatic selection, confirmation and token precedence. Lines 565–603 cover money movement, mandate data, metadata clearing, account context, payment method inputs, Radar and redirects. Lines 605–620 cover single-use mandates, future usage and client SDK handling.

## December 29, 2026 · Update a PaymentIntent

Stripe’s December 29, 2026 Update API reference lists `vipps` as an exclusion for an individual PaymentIntent and explains when a card statement descriptor causes an error or gets truncated. `POST /v1/payment_intents/{id}` updates and returns an existing PaymentIntent without confirming it.

- Supply the PaymentIntent ID. Changing `payment_method` always requires reconfirmation. Other changes may require it. Stripe recommends the Confirm API to update supported properties and confirm together.
- A publishable-key request requires the PaymentIntent’s `client_secret`. Once `setup_future_usage` is set, a publishable-key request can only change it from `on_session` to `off_session`.
- A payment method attached to another Customer or another Account cannot be used under the corresponding ownership model. With `setup_future_usage`, methods other than `card_present` attach to the supplied Customer or Account after confirmation and completion of required user actions. For non-wallet `card_present`, Stripe creates and attaches a `generated_card` instead.
- Use `excluded_payment_method_types` to exclude methods for this payment. Stripe returns compatible candidates from `allowed_payment_method_types` in the response’s `payment_method_types`.
- For card charges, setting `statement_descriptor` causes an error. Use `statement_descriptor_suffix`. A suffix over 22 characters causes an error. If a valid suffix combined with the account prefix exceeds 22 characters, Stripe truncates the complete descriptor.
- An empty `payment_method` string clears the field. An empty metadata value removes the corresponding key, and an empty `metadata` value removes all keys. In live mode, specifying `receipt_email` sends a receipt for the resulting payment regardless of email settings.

> [!warning] Contradiction
> The parameter description names `automatic_async` as the capture default. The metadata-only example omits `capture_method` and returns a non-live PaymentIntent in `requires_payment_method` with `capture_method=automatic`. The example leaves the effect of omitting this field on an existing Intent unresolved.

On November 7, 2026, Update listed `vipps` among allowed methods but omitted it from exclusions (lines 384–385 and 440–609). On December 29, 2026, Update explicitly listed it in both inputs (lines 384–385, 440–442 and 602–603). November described the account prefix and 22-character suffix limit without specifying overflow behavior (lines 664–667). December specifies an error for a suffix over 22 characters and truncation when a valid suffix makes the combined descriptor exceed 22 characters (lines 667–670). Both captures reject `statement_descriptor` for card charges (November line 660, December line 663). The `shopeepay` description changed from Shopeepay to ShopeePay / SPayLater with the enum unchanged (both dates, lines 342–343). The cURL example added a trailing colon to the secret-key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 21–24). The update and reconfirmation rules stayed the same (both dates, lines 7–9). These edits establish no rollout date, account eligibility or minimum API version.

Evidence — [[raw/stripe-api-payment-intents-update-2026-12-29|Update a PaymentIntent, December 29]] · December 29, 2026 lines 5–24, 91–97 and 678–680 cover the operation, example request, required ID, allowed methods and return value. Lines 27–89 and 396–435 cover the example response, amount, fees, capture, credentials, currency and ownership. Lines 342–343, 384–385, 440–442 and 602–603 identify the method entries. Lines 617–655 cover metadata, payment methods, receipts and future use. Lines 660–676 cover descriptors and transfers.

## December 29, 2026 · Retrieve a PaymentIntent

`GET /v1/payment_intents/{id}` retrieves an existing PaymentIntent by its required ID. Client-side retrieval with a publishable key requires the PaymentIntent’s `client_secret` in the API query string and returns only a subset of properties.

Stripe directs readers to the PaymentIntent object reference for details of the restricted response. The secret-key example shows a non-live PaymentIntent in `requires_payment_method` with no payment method or latest Charge. It leaves retrieval after cancellation unresolved.

On November 7, 2026, the `client_secret` description referred to retrieving “the source” (line 96). On December 29, 2026, it correctly names “the PaymentIntent” (line 96). Both captures already required the Intent’s client secret for publishable-key retrieval and restricted the returned properties (both dates, lines 7–11 and 92–100). The cURL example added a trailing colon to the secret-key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 23–25). These edits establish no new retrieval requirement or minimum API version.

Evidence — [[raw/stripe-api-payment-intents-retrieve-2026-12-29|Retrieve a PaymentIntent, December 29]] · December 29, 2026 lines 5–11 cover retrieval and client-side restrictions, 13–26 cover the prerequisite and secret-key request, 28–88 show the example response, and 90–100 specify the parameters and return value.

## December 29, 2026 · Create a PaymentIntent

Stripe’s December 29, 2026 Create API reference documents how to exclude `vipps` from an individual PaymentIntent and distinguishes an invalid card statement suffix from an overlong combined descriptor. `POST /v1/payment_intents` creates and returns a PaymentIntent and can attempt confirmation in the same call.

- For card charges, use `statement_descriptor_suffix`. A suffix longer than 22 characters causes an error. If a valid suffix and the account prefix produce a descriptor longer than 22 characters, Stripe truncates the complete descriptor. Setting `statement_descriptor` for a card charge causes an error.
- Use `excluded_payment_method_types` to exclude methods for this payment. Separately, `allowed_payment_method_types` supplies candidates from which Stripe returns compatible `payment_method_types`. Enabling `automatic_payment_methods` selects compatible Dashboard-enabled methods.
- `confirm` defaults to `false`. Set `confirm=true` to attempt confirmation immediately and use Confirm API parameters. Automatic confirmation permits a publishable key and needs no reconfirmation after required actions. Manual confirmation requires a secret key for every attempt and explicit server reconfirmation when the Intent returns to `requires_confirmation`.
- Supply the matching Customer ID for a Customer-attached method. A method attached to another Customer or another Account cannot be used in the respective ownership model. With `setup_future_usage`, methods other than `card_present` attach to the specified Customer or Account after confirmation and required user actions. For non-wallet `card_present`, Stripe creates and attaches a `generated_card` instead.

> [!warning] Contradiction
> The parameter description names `automatic_async` as the capture default. The example omits `capture_method` and shows `automatic` in a non-live response with `requires_payment_method`. The example does not resolve the discrepancy or demonstrate capture.

On November 7, 2026, `vipps` appeared in the allowed list but was absent from the exclusion list (lines 376–377 and 452–621). On December 29, 2026, Create explicitly listed `vipps` in both lists (lines 376–377, 452–454 and 614–615). November documented the 22-character suffix limit and prefix combination without explaining overflow (lines 697–700). December specifies an error for a suffix over 22 characters and truncation when a valid suffix makes the combined descriptor exceed 22 characters (lines 700–703). Both captures reject `statement_descriptor` for card charges (November line 693, December line 696). The `shopeepay` description changed from Shopeepay to ShopeePay / SPayLater without changing the enum (both dates, lines 334–335). The cURL example added a trailing colon to the secret-key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 16–21). These edits establish neither a rollout date nor a minimum API version.

Evidence — [[raw/stripe-api-payment-intents-create-2026-12-29|Create a PaymentIntent, December 29]] · December 29, 2026 lines 5–22 and 714–716 cover creation and return. Lines 24–84 and 388–430 cover the example, amount, currency, capture and confirmation. Lines 88–89, 334–335, 376–377, 397–398, 452–454 and 614–615 cover method selection. Lines 432–444, 449–450, 629–639, 650–653, 672–688 and 711–712 cover ownership, confirmation-only inputs, future use and client SDK handling. Lines 693–703 cover statement descriptors.

## December 29, 2026 · Payment status updates

Check the PaymentIntent’s `status` through the API or inspect its JSON in Workbench Inspector to resolve ambiguous Dashboard labels. Fulfill orders asynchronously on your server when Stripe sends `payment_intent.succeeded`.

- A Dashboard label of **Failed** can correspond to several Intent states. A failed payment attempt returns the Intent to `requires_payment_method` for retry. Inspect `last_payment_error`, invite the customer to try another payment method and reuse the Intent for the purchase.
- Stripe.js normally handles required actions during confirmation. Advanced integrations can inspect `next_action` for method-specific steps. Separate capture requires capturing authorized funds. For delayed confirmation, wait through `processing` for success or failure, which can take several days. Polling is less reliable than webhooks and can trigger rate limits.

On November 7, 2026, the local webhook example used `stripe listen --forward-to` without a stated minimum CLI version (lines 166–170). On December 29, 2026, the guide requires Stripe CLI v1.51.0 or later for the illustrated local forwarding step and adds `--all-snapshot` to the example (lines 162–168). The webhook definition changed from an HTTPS JSON notification to a configurable endpoint, while the server fulfillment guidance and PaymentIntent payload stayed the same (November lines 102–110, December lines 98–106). The Charge listing example corrected the ID placeholder spelling without changing the `payment_intent` filter (November lines 191–196, December lines 189–194).

Evidence — [[raw/stripe-payments-payment-intents-verifying-status-2026-12-29|Payment status updates, December 29]] · Lines 15–31 cover Dashboard mappings, 33–94 cover Stripe.js checks, 96–169 cover webhook handling and local forwarding, and 173–195 cover Charge history.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/payment-intents/verifying-status

The November 7, 2026 payment status guide explained how to interpret Dashboard payment labels, check PaymentIntent outcomes in Stripe.js, handle fulfillment through server webhooks and inspect associated Charges.

- Dashboard labels summarized payment state. The guide directed readers to the API or Workbench Inspector for the authoritative PaymentIntent `status`. Expired attempts and specific decline codes could affect the mapping (raw lines 15–21).
- `requires_payment_method`, `requires_confirmation` and `requires_action` generally appeared as **Incomplete**. For `requires_payment_method`, the payment method, amounts and errors could produce **Partially paid**, **Waiting on funding** or **Failed**. Authentication or error conditions could produce the same alternatives for `requires_action` (raw lines 25–27).
- `processing` appeared as **Pending** for asynchronous methods after required actions were complete. Confirmation could take several days and success remained uncertain. With separate capture, `requires_capture` appeared as **Uncaptured** when no amount had been received and **Partial capture** when any amount had been received (raw lines 28–29).
- `succeeded` indicated a completed payment flow. Later refunds, disputes and other Charge outcomes could change the Dashboard display while the Intent remained `succeeded`. A failed attempt returned the Intent to `requires_payment_method` for retry. A `canceled` Intent generally appeared as **Canceled**, but could appear as **Failed** if canceled during a failed invoice flow and its latest Charge failed (raw lines 30–35).
- The Stripe.js example used `confirmPayment` with `redirect: 'if_required'`. The guide described a successful returned Intent as `succeeded`, or `requires_capture` for later capture. Required authentication delayed resolution until completion or timeout. Stripe.js normally handled additional actions automatically, while advanced integrations could inspect `next_action` for method-specific steps (raw lines 37–43 and 45–73).
- Independently, `retrievePaymentIntent(clientSecret)` exposed status, amount and currency while hiding metadata and customer information. The guide illustrated `requires_action` for incomplete checkout and `requires_payment_method` for failure. Its example also accounted for processing, cancellation and API errors (raw lines 75–96).
- Client checks supported customer feedback. The guide advised asynchronous server fulfillment on `payment_intent.succeeded` because customers could leave the page. Its Ruby example verified the webhook signature and rejected invalid payloads or signatures with HTTP 400. Polling was less reliable and could trigger rate limits (raw lines 100–149).
- For delayed confirmation, the guide advised waiting through `processing` for success or failure. `amount_capturable_updated` signaled authorization and readiness for capture. On failure, inspect `last_payment_error`, invite another payment method and reuse the same Intent for the purchase (raw lines 153–164).
- `latest_charge` identified the most recent Charge. To retrieve the full history, including unsuccessful Charges, the guide showed `GET /v1/charges` with the PaymentIntent ID in the `payment_intent` query parameter (raw lines 175–197).

## Summary

This combined [[stripe|Stripe]] reference brings together the Payment Intents implementation guide, asynchronous capture, the April and November Intent lifecycle and Setup Intents API guides, and a separate April guide for status monitoring. A PaymentIntent tracks an attempt to collect payment. Confirmation can require further action, delayed processing, or a separate capture. A SetupIntent prepares payment credentials for future use without an initial charge.

## Payment Intents API implementation guide

The 2026-04-19 and 2026-11-07 captures of [The Payment Intents API](https://docs.stripe.com/payments/payment-intents) describe the same core integration. Create a PaymentIntent on your server once you know the amount and currency. Associate its ID with the cart or customer session so interrupted checkouts can reuse the Intent, and update the amount when appropriate. Use a cart- or session-based idempotency key when creating the Intent to prevent duplicate Intent creation for that purchase. Multiple attempts can create multiple associated Charge objects. The separate November Payment Intents API reference scopes the at-most-one-successful-Charge rule to a single PaymentIntent (`raw/stripe-api-payment-intents-2026-11-07.md`, lines 80–85).

- [[raw/stripe-api-payment-intents-2026-11-07]] — Payment Intents v1 endpoint and event map.

- [[raw/stripe-api-payment-intents-search-2026-11-07]] — Search PaymentIntents. Raw line 7 scopes strict-consistency and India caveats. Lines 87–100 cover query and cursor paging.

### Create a PaymentIntent API

The November 7, 2026 [Create API reference](https://docs.stripe.com/api/payment_intents/create) documents `POST /v1/payment_intents` and returns a PaymentIntent. Attach a payment method and confirm to continue, or use `confirm=true` to attempt confirmation in the creation call and include [[source-stripe-api-payment-intents-confirm|Confirm API parameters]]. `confirm` defaults to false. The capture labels `amount` and `currency` optional. The `2026-10-28.endive` example supplies both and enables automatic payment methods, so it does not demonstrate when they can be omitted (raw lines 5–22, 388–410, 412–413, 429–430 and 711–713).

`allowed_payment_method_types` is an input list. Stripe returns the compatible subset in `payment_method_types`, using other Intent parameters. Enabling `automatic_payment_methods` uses the compatible subset of methods enabled in Dashboard. The exclusion list is a separate input. See the [[stripe-payment-intents#Server SDK 23.0.0 Endive Boundary|dated REST and SDK boundary]] for the legacy request field (raw lines 88–89, 397–398 and 452–621).

Automatic confirmation is the documented default and permits a publishable key. Manual confirmation requires a secret key for payment attempts, with explicit server reconfirmation when required actions return the intent to `requires_confirmation`. Explicit request values override matching ConfirmationToken values. `error_on_requires_action`, `mandate`, `mandate_data`, `off_session` and `return_url` are available only with `confirm=true`. The Charges migration fallback uses `customer.default_source` when confirming without `payment_method`; the reference recommends supplying a method explicitly (raw lines 415–427, 449–450, 626–650 and 669–670). See [[source-stripe-inapp-migrate-confirmation-tokens]] and [[source-stripe-migrate-basic-card-integration]] for the separate integration paths.

If a supplied PaymentMethod is attached to a Customer, supply that Customer's ID. The separate `customer_account` identifies an Account representing the customer and excludes methods attached to other Accounts. When `setup_future_usage` is set, methods other than `card_present` attach to the supplied Customer or Account after confirmation and completion of required actions. For non-digital-wallet `card_present`, Stripe instead creates and attaches a `generated_card`. The digital-wallet `card_present` case is unspecified (raw lines 432–444, 647–650 and 672–685).

The capture prose sets `automatic_async` as the capture default. The Endive request omits `capture_method`, while its non-live, unconfirmed response fixture shows `automatic`. See [[#Asynchronous capture]] for the separate guide and version scope, and [[#Descriptor and metadata boundaries]] for the card descriptor error and suffix. For the Connect inputs and application fee cap, see raw lines 394–395, 641–642 and 702–706 (fixture raw lines 26–84, capture raw lines 400–410 and descriptor raw lines 690–700).

- [[source-stripe-payment-intents#August 2025 Basil PaymentIntent payment method exclusions]] — 2025-08-27.basil reference. Dated PaymentIntent exclusions and separate Checkout coverage.

### Update a PaymentIntent API

The November 7, 2026 [Update API reference](https://docs.stripe.com/api/payment_intents/update) documents `POST /v1/payment_intents/{id}` with a required ID. It updates properties without confirming and returns a PaymentIntent. Changes can require reconfirmation, and changing `payment_method` always does. Use the [[source-stripe-api-payment-intents-confirm|Confirm API]] to combine confirmation with supported property updates. Pass an empty string to unset `payment_method`, or use `payment_method_data` to create a method. See [[source-stripe-checkout-dynamic-amounts|dynamic amount guidance]] for the separate client refresh and amount-update flow (raw lines 5–9, 91–94, 620–629 and 675–677).

A publishable-key request requires the intent's `client_secret`. Once `setup_future_usage` is set, a publishable-key request can only change it from `on_session` to `off_session`. A method attached to another Customer or another Account cannot be used in the respective model. Where `setup_future_usage` applies, methods other than `card_present` attach to the supplied Customer or Account after confirmation and any required actions. For non-digital-wallet `card_present`, Stripe creates and attaches a `generated_card` instead. The digital-wallet `card_present` case is unspecified (raw lines 417–435 and 637–652).

Stripe returns compatible methods from the input `allowed_payment_method_types` in the response `payment_method_types`. The separate exclusion list is an input. See the [[stripe-payment-intents#Server SDK 23.0.0 Endive Boundary|Endive field distinction]] for the versioned request and response types (raw lines 96–97 and 440–441).

The `2026-10-28.endive` request changes metadata only. Its non-live `requires_payment_method` fixture shows `capture_method=automatic`, while the generic parameter prose names `automatic_async` as the default. The pending-intent example does not establish capture-mode changes when the field is omitted or a complete state and error matrix. For descriptor, fee and transfer constraints, see raw lines 402–403 and 657–673 (fixture raw lines 11–89, capture raw lines 405–415).

### Client secret delivery and outcome

The server creates or retrieves the Intent and gives only the customer its Intent-scoped client secret, through a TLS-protected endpoint for a single-page app or a rendered checkout form. Keep the merchant secret API key and full PaymentIntent object server-side. The Intent secret can complete payment for the amount on the Intent. Keep it out of logs and merchant-built URLs. The separate [[source-stripe-payment-intents-quickstart|April Stripe.js quickstart]] describes a provider-appended return query for retrieving status and displaying a message. It gives no authority for fulfillment or permission to log the secret.

Confirming the Intent attempts payment. Monitor verified server webhook events for success or failure and use them for fulfillment. The April status guide shows signature verification, `last_payment_error.message` for failure, `latest_charge` for the latest attempt, and `next_action` when an advanced integration handles required action directly. It distinguishes `payment_intent.processing`, `payment_intent.succeeded`, `payment_intent.amount_capturable_updated`, and `payment_intent.payment_failed`. It recommends webhooks over polling and shows local forwarding with the Stripe CLI.

- [[source-stripe-api-payment-intents-confirm]] — Explicit PaymentIntent confirmation, required actions and credential scope.

- [[raw/stripe-changelog-2019-02-11-renames-authorize-with-url-redirect-to-url-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent redirect action naming.

- [[raw/stripe-changelog-2019-02-11-renames-next-source-action-next-action-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent next action naming.

#### Retrieve a PaymentIntent API

The November 7, 2026 [Retrieve API reference](https://docs.stripe.com/api/payment_intents/retrieve) documents `GET /v1/payment_intents/{id}` for a previously created PaymentIntent. It says a valid ID returns a PaymentIntent. Client-side use with a publishable key requires the intent's `client_secret` in the API query and returns only a subset of fields. The endpoint directs readers to the [[source-stripe-api-payment-intents-object|PaymentIntent object reference]] for details. This is API query behavior. Follow the separate client-secret delivery and logging practices above in application code (raw lines 5–11 and 90–100).

The `2026-10-28.endive` server example uses a secret-key placeholder after creating an intent. The non-live response has `requires_payment_method` and no latest Charge or attached method. It does not show the publishable-key projection or a payment outcome. The separate [[source-stripe-api-payment-intents-cancel|Cancel reference]] uses broad wording about failed operations after cancellation. Neither example shows a GET on an already canceled intent, so that behavior remains unresolved (Retrieve raw lines 13–88 and 98–100, Cancel raw line 9).

### Checkout Sessions and Payment Intents

Both implementation-guide captures recommend Checkout Sessions with the Payment Element for most integrations and describe Adaptive Pricing as a Checkout Sessions feature. Their Checkout examples use the Checkout **Session** client secret for `ui_mode: 'elements'`. The React example uses `CheckoutElementsProvider` from `@stripe/react-stripe-js/checkout` and `checkout.confirm`. The HTML example uses `stripe.initCheckoutElementsSdk`, mounts a Payment Element, and confirms through actions returned by `loadActions()`. The lower-level Payment Intents path instead initializes Stripe.js Elements with the **PaymentIntent** client secret and uses the Intent flow's client confirmation. See [[stripe-checkout]] for exact SDK versions and [[source-stripe-checkout-sessions]] for the separate captured overview, whose examples retain `ui_mode: 'custom'`.

### Descriptor and metadata boundaries

Both guide captures' descriptor introductions suggest `statement_descriptor` for a different per-card description. Their explicit note and examples instead use `statement_descriptor_suffix` for card charges and `statement_descriptor` for non-card charges. The November Create reference confirms the non-card parameter errors on card charges (`raw/stripe-api-payment-intents-create-2026-11-07.md`, lines 690–700). For a dynamic card descriptor, the account prefix, asterisk and space separator, and suffix count toward the combined 22-character limit.

The April descriptor and metadata examples explicitly submit `payment_method_types` on PaymentIntent Create. The November cURL examples omit it without stating an API version or a reason. The separate November-captured Endive changelog documents HTTP 400 with `payment_method_types_no_longer_supported` on the linked `2026-09-30.endive` Create endpoint while retaining the read-only object property. Its Impact section also names `2026-08-26.preview`, leaving the first affected version unresolved. See [[stripe-payment-intents#Server SDK 23.0.0 Endive Boundary|the separate exact-version server SDK boundary]].

Use non-sensitive reference values such as an order ID in metadata. The PaymentIntent copies its metadata to a Charge at Charge creation. Later edits on the Intent leave earlier Charges unchanged. Keep sensitive data, including personally identifiable information and card details, out of metadata and description. The guides separately discuss custom Radar metadata rules. April names **Radar for Fraud Teams**, and November names **Radar Plus**. The names are dated guide wording and leave plan equivalence and eligibility unresolved.

- [[source-stripe-api-metadata]] — General API metadata limits and visibility. PaymentIntent-to-Charge copying follows the dated guide.

- [[#May 2026 Dahlia destination payment description and metadata|May 2026 Dahlia destination payment fields]] — Connect destination payment description and metadata scope.

- [[raw/stripe-api-payment-intents-increment-authorization-2026-11-07]] — Endpoint-specific statement descriptor wording for Increment Authorization, raw lines 115–118.

- [[source-stripe-payment-intents#May 2026 Dahlia destination payment description and metadata]] — 2026-05-27.dahlia reference. Dated destination payment description and metadata across named surfaces.

- [[raw/stripe-changelog-endive-2026-09-30-removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents-2026-11-07]] — 2026-09-30.endive reference. Dated PaymentIntent and SetupIntent payment method types migration.

- [[source-stripe-connect-charges#November 2026 Connect statement descriptor resolution]] — Connect statement descriptor account resolution and dynamic suffix fields.

### Dated implementation changes

November uses cURL in place of some Node examples and Ruby/ERB in place of the Express/Handlebars client-secret examples. It changes quickstart navigation and adds a lifecycle link. The sandbox aside in the November implementation and lifecycle guides is separate tooling guidance. It describes a help invocation as provisioning, while the separate November CLI reference documents logged-out provisioning through the create operation with an email or Git identity and seven-day expiry, and a Dashboard management path for logged-in users. Provisioning by help invocation is unverified.

- [[raw/stripe-changelog-dahlia-2026-03-25-card-not-present-payments-surcharge-configuration-options-2026-11-07]] — 2026-03-25.preview reference. Dated preview card-not-present surcharge configuration.

#### August 2025 Basil PaymentIntent payment method exclusions

The August 27, 2025 Basil changelog adds `excluded_payment_method_types` on [[#Create a PaymentIntent API|PaymentIntent Create]] and the [[source-stripe-api-payment-intents-object|PaymentIntent object]]. Use it to exclude methods for an individual transaction. The Impact prose says the returned `payment_method_types` leaves them out and that Checkout or Elements do not display the excluded methods in this path. The introductory field hyperlink points to Update, while the prose and REST change row identify Create and the object. The direct header is `Stripe-Version: 2025-08-27.basil`. No eligible-method list or validation behavior is supplied. See [[source-stripe-dynamic-payment-methods#Integration and transaction exclusions|the separate dynamic methods guide]] for its dated scope. (Changelog raw lines 9–21 and 67–74.)

PHP lists the object binding only. The other SDK tables list the object and Create-linked parameter types. (Changelog raw lines 23–63.)

#### November 2025 Clover card-present PaymentIntent capture options

The `2025-11-17.clover` note describes the optional server API field `payment_method_options.card_present.capture_method`. `manual` places funds on hold for explicit capture after authorization. `manual_preferred` prioritizes manual capture, with `automatic` behavior where appropriate for the presented card's supported network so lack of manual capture need not cause a decline. The note gives no network eligibility matrix, concrete state-transition or error contract, device support list or live transaction result. (November changelog lines 9–18.)

The REST table lists the nested field on [[#Create a PaymentIntent API|Create]], [[#Update a PaymentIntent API|Update]], [[source-stripe-api-payment-intents-confirm|Confirm]] and the [[source-stripe-api-payment-intents-object|PaymentIntent object]]. Ruby, Python, PHP, Java and Node.js list all three operation bindings and the object. Go lists Confirm, Create and the object. .NET lists Create and the object. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. (Lines 22–79.)

This nested capture option has its own scope alongside the top-level PaymentIntent capture field and [[stripe-terminal#PaymentIntents for Terminal|Terminal client confirmation]]. See [[source-stripe-terminal-regional#March 2025 Basil Interac capture method migration|March 2025 Interac capture method migration]] for the separate dated change. The November note alone does not establish first availability.

#### May 2026 Dahlia destination payment description and metadata

The May 27, 2026 Dahlia release documents `transfer_data.payment_data` on PaymentIntent Create for setting the destination payment’s `description` and `metadata` independently of the Transfer. Description allows up to 5,000 characters and each metadata value up to 500. Stripe describes the addition as backward compatible and useful for reconciliation and support.

The REST table groups `description`, `metadata` and `payment_data` under `transfer_data` for PaymentIntent Create, Update and object readback. The `description` row also names Charge Create under `transfer_data`. The `metadata` and `payment_data` row names only the PaymentIntent surfaces, so the broader prose leaves the exact Charge nesting and metadata support unspecified. The note also leaves mutation of an already-created destination payment and clearing behavior unspecified. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. See [[#Descriptor and metadata boundaries|ordinary PaymentIntent metadata scope]] and [[stripe-connect-transfers#Transfers|the separate Transfer resource]].

#### September 2026 Endive India pending mandate duplicate references

The September 30, 2026 Endive changelog extends duplicate-reference validation for India recurring card mandates. Creating or confirming a PaymentIntent or SetupIntent with a reference already associated with a pending mandate returns `resource_already_exists`. Previously, the validation only rejected references associated with an active mandate, so a duplicate request could succeed while the earlier mandate was still pending. Use a unique reference for each distinct mandate (changelog raw lines 9–17).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 21–28). The note leaves the exact request path, uniqueness namespace, inactive-mandate reuse, HTTP status, and synchronization and retry behavior unspecified. See [[source-stripe-api-mandates-object#Payment permission and status|Mandate status]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Lifecycle and cancellation

The 2026-04-19 and 2026-11-07 captures of [How Payment Intents and Setup Intents work](https://docs.stripe.com/payments/paymentintents/lifecycle) use “immediate charge” to describe the PaymentIntent's purpose. Creation establishes an attempt. Confirmation and authorization can lead to different states before collection completes. The November guide presents the two Intent lifecycles side by side and links to the [Dashboard-to-PaymentIntent status mapping](https://docs.stripe.com/payments/payment-intents/verifying-status.md#payment-status-mapping). The April guide explicitly describes typical card processing as quicker and outside `processing`, while the November guide describes the asynchronous branch.

| State | PaymentIntent | SetupIntent |
| --- | --- | --- |
| `requires_payment_method` | Needs a method, including after a failed attempt | Needs a method, including after failed setup |
| `requires_confirmation` | Ready to confirm | Ready to confirm |
| `requires_action` | Needs additional action, such as 3DS | Needs additional action, such as 3DS |
| `processing` | Can await a delayed payment outcome | Setup is still processing |
| `requires_capture` | Separate authorization has made funds available for capture. Attempting capture can lead to processing or success. | Payment capture is outside the setup flow |
| `succeeded` | Payment flow completed. See asynchronous capture for deferred fields. | Setup completed for future use without charging |
| `canceled` | No further payment attempts on that Intent | No further setup attempts on that Intent |

Versions before 2019-02-11 use `requires_source` and `requires_source_action` for the corresponding statuses. Excessive PaymentIntent confirmations can cause automatic cancellation.

- [[source-stripe-api-payment-intents-verify-microdeposits]] — Verify PaymentIntent microdeposits as a separate required-action route.

Both lifecycle captures describe **PaymentIntent cancellation** before `processing` or `succeeded`, with a limited and variable exception during `processing` for ACH, ACSS, AU BECS, BACS, NZ BECS, and SEPA. An attempt during that window can fail. Canceling a PaymentIntent irreversibly prevents future payment attempts on it and releases any held funds. The separate November PaymentIntent Cancel API reference lists eligible states and allows direct cancellation of a Checkout Session’s PaymentIntent only in `requires_capture`. Otherwise follow the Session expiration path where applicable. Its request example specifies `2026-10-28.endive` (`raw/stripe-api-payment-intents-cancel-2026-11-07.md`, lines 7–25). See [[source-stripe-api-payment-intents-cancel]] for the separate Cancel API status and failure contract.

Both lifecycle captures describe **SetupIntent cancellation** before `processing` or `succeeded`. It irreversibly prevents future setup attempts on that SetupIntent. The limited bank-debit processing exception and held-funds rule above apply to PaymentIntents.

- [[source-stripe-api-payment-intents-object]] — PaymentIntent object reference, including lifecycle states and transient diagnostics.

- [[source-stripe-api-setup-intents-confirm]] — SetupIntent Confirm API transitions, client-secret requirements, and token precedence.

- [[source-stripe-api-setup-intents-object]] — SetupIntent object statuses, payment-method ownership, and preceding attempt fields.

- [[source-stripe-api-setup-intents-verify-microdeposits]] — SetupIntent microdeposit verification. The PaymentIntent and mandate setup routes are separate.

- [[raw/stripe-changelog-2018-11-08-several-changes-payment-intents-private-beta-2026-11-07]] — 2018-11-08 archived Stripe API reference. PaymentIntent private beta migration restrictions.

- [[raw/stripe-changelog-2019-02-11-renames-several-statuses-payment-intents-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent state names.

### November 2026 SetupIntent Cancel API

The [November 7 Cancel reference](https://docs.stripe.com/api/setup_intents/cancel) documents `POST /v1/setup_intents/{id}/cancel`. The SetupIntent must be in `requires_payment_method`, `requires_confirmation` or `requires_action`. A direct cancel is unavailable for a Checkout Session's SetupIntent. The reference directs callers to [expire the Checkout Session](https://docs.stripe.com/api/checkout/sessions/expire.md) (Cancel raw lines 5–9).

The ID is required. Optional `cancellation_reason` accepts `abandoned`, `requested_by_customer` or `duplicate`. The endpoint returns the SetupIntent on success and an error if it is already canceled or outside a cancelable state. The `2026-10-28.endive` secret-key fixture illustrates `status=canceled` and a null reason in test mode (Cancel raw lines 18–24, 28–61 and 63–77).

> [!warning] Canceled-state retrieval is unresolved
> Cancel says setup is abandoned and “any operations on the SetupIntent fail with an error” (Cancel raw line 9). The separate [November 7 Retrieve reference](https://docs.stripe.com/api/setup_intents/retrieve) generally says a valid ID returns a SetupIntent. Its fixture has `requires_payment_method` (Retrieve raw lines 60 and 75). Neither fixture demonstrates retrieval after cancellation.

See [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle]].

- [[source-stripe-payment-intents#November 2026 SetupIntent Retrieve API]] — Separate retrieval contract and the unresolved read behavior after cancellation.

### November 2026 SetupIntent Retrieve API

The [November 7 Retrieve reference](https://docs.stripe.com/api/setup_intents/retrieve) documents `GET /v1/setup_intents/{id}` for a previously created SetupIntent. It requires the ID and generally says a valid ID returns the SetupIntent. Client-side retrieval with a publishable key requires the SetupIntent's `client_secret` in the API query string and returns a subset of fields (Retrieve raw lines 5–11 and 65–75). See [[source-stripe-api-setup-intents-object|SetupIntent object reference]] and the [[source-stripe-save-and-reuse-elements#Setup Intents Path|Payment Element setup path]] for separate object and integration context.

The `2026-10-28.endive` server-side example uses a secret-key placeholder. Its test-mode response shows `requires_payment_method` and no latest attempt. The fixture illustrates server retrieval. It leaves the exact publishable-key response projection and error details unspecified (Retrieve raw lines 20–63 and 65–75).

> [!warning] Canceled-state retrieval is unresolved
> The [November 7 Cancel reference](https://docs.stripe.com/api/setup_intents/cancel) states that “any operations on the SetupIntent fail with an error” after cancellation (Cancel raw line 9). Retrieve gives a general valid-ID return rule and its fixture has `requires_payment_method` (Retrieve raw lines 60 and 75). Neither capture demonstrates a GET on a canceled SetupIntent.

See [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle]].

- [[source-stripe-payment-intents#November 2026 SetupIntent Cancel API]] — Cancel state prerequisites and its broad operations-after-cancellation wording.

## Saving a payment method

The April 19 and November 7, 2026 captures of [The Setup Intents API](https://docs.stripe.com/payments/setup-intents) describe saving credentials for future use without an initial charge. Stripe updates the SetupIntent through any required customer authentication or bank validation. Set `SetupIntent.usage` to `on_session` for customer-present-only use or `off_session` for off-session or mixed use. Omission defaults to `off_session`. `PaymentIntent.setup_future_usage` describes intended reuse when saving during a payment in the separate implementation guide.

For future customer-facing display, obtain explicit consent and use `allow_redisplay` to distinguish methods saved for offline use from methods eligible to appear in checkout. For off-session charging, obtain an upfront agreement or mandate with opt-in terms that cover permission to initiate a payment or series of payments, anticipated frequency, and how the amount is determined. Consent and mandates remain separate from issuer authentication and Stripe's intended-use optimization.

`off_session` can move card authentication into setup and reduce friction later. Properly saved off-session card payments under an agreement can qualify as merchant-initiated transactions, with any SCA exemption conditional. Issuers can still decline or require later authentication. If an off-session card payment requires authentication, bring the customer back online to complete that payment.

- [[raw/stripe-api-setup-attempts-2026-11-07]] — Setup Attempt denotes the success or failure of an attempt to set up a payment method. See the SetupIntent guide for lifecycle context.

- [[source-stripe-api-setup-intents-confirm]] — SetupIntent Confirm API transitions, client-secret requirements, and token precedence.

- [[source-stripe-api-setup-intents-object]] — SetupIntent object statuses, payment-method ownership, and preceding attempt fields.

- [[source-stripe-api-setup-attempts-object]] — SetupAttempt object fields for an individual attempt, including its retained per-attempt state and method details.

- [[raw/stripe-api-setup-attempts-list-2026-11-07]] — List SetupAttempts by required SetupIntent ID. See the dated request and response.

- [[raw/stripe-api-setup-intents-2026-11-07]] — SetupIntent family, its unconfirmed-intent guidance, and automatic Customer attachment on successful setup (raw lines 54–58).

- [[source-stripe-api-setup-intents-list]] — List SetupIntents and distinguish Customer setup from in-context account money movement.

### September 2026 preview card-on-file usage indicators

The September 30, 2026 preview adds two options under `payment_method_options.card`. Use `setup_credential_usage` to declare the intended use when saving a card with a SetupIntent or a PaymentIntent that uses `setup_future_usage`. Use `stored_credential_usage` to declare the usage type when subsequently charging the saved card off-session. Stripe says the resulting Charge returns that latter value (changelog raw lines 9–12).

| REST fields | Named requests and readback |
| --- | --- |
| `setup_credential_usage` and `stored_credential_usage` | PaymentIntent Create, Update and Confirm, plus the PaymentIntent object under `payment_method_options.card`. The matrix also lists both on the [[source-stripe-api-charges-object\|Charge]] object under `payment_method_details.card`. |
| `setup_credential_usage` | SetupIntent Create, Update and Confirm, plus the [[source-stripe-api-setup-intents-object\|SetupIntent object]] under `payment_method_options.card`. |
| `stored_credential_usage` | [[source-stripe-api-payment-record-object\|Payment Record]] and [[source-stripe-api-payment-attempt-record-object\|Payment Attempt Record]] objects under `payment_method_details.card`. |

The [[source-stripe-api-payment-record-object#December 2025 Clover Payment Record card details|December 2025 Clover changelog]] names `stored_credential_usage` in the card fields described as previously available on Charge and already lists it on both Payment Record and Payment Attempt Record (December changelog raw lines 18–22 and 30). The September REST table lists that readback as Added again (September changelog raw line 32). The captures leave the reason for the repeated listing and first availability unresolved.

The matrix specifies the named surfaces (raw lines 26–32). The Go and .NET tables link fewer named request operations, leaving support for omitted rows unresolved (raw lines 74–88). Stripe uses the indicators as an input when representing a transaction to card networks and says integrations are unaffected unless they adopt the options. The note gives no accepted values, defaults, validation rules, per-network mapping, or compliance or authorization outcome. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 16–22 and 90–99). See the separate consent and authentication guidance in [[stripe-saved-payment-methods#Off-Session Charging|Off-Session Charging]].

### November 2026 SetupIntent Create API

The [November 7 Create reference](https://docs.stripe.com/api/setup_intents/create) documents `POST /v1/setup_intents`. Attach a PaymentMethod and [[source-stripe-api-setup-intents-confirm|confirm]] to collect any required permissions for future use. `confirm=true` attempts confirmation during creation and defaults to `false`. Explicit request values override overlapping ConfirmationToken values. `mandate_data` and `return_url` require `confirm=true`. Use `use_stripe_sdk=true` when confirming server-side and handling next actions with Stripe.js, iOS or Android (raw lines 5–9, 370–376, 573–574, 596–597 and 613–618).

With `customer` or `customer_account`, successful setup attaches the PaymentMethod to the specified Customer or Account. A method attached to a different owner of the corresponding type cannot be used. `attach_to_self` covers the in-context Stripe Account's own money movement. It cannot be `true` for Customer setup and defaults to `false` when attaching to a Customer. `flow_directions` separately describes inbound use, outbound use or both (raw lines 362–386 and 562–571). See [[stripe-setup-intents#Ownership and payment method setup|SetupIntent ownership]].

`allowed_payment_method_types` filters offered types and `excluded_payment_method_types` identifies types to exclude. Enabling `automatic_payment_methods` uses compatible Dashboard-enabled methods. An optional `payment_method` supplies an ID, while `payment_method_data` creates and sets a method. The `single_use` input generates a mandate on successful setup for the specified eligible methods. `usage` defaults to `off_session`, with `on_session` for customer-present reuse (raw lines 62–63, 367–368, 391–392, 582–594 and 599–611).

The `2026-10-28.endive` secret-key example enables automatic payment methods and shows a non-live `requires_payment_method` result with no method or mandate (raw lines 11–58). For the separate mobile and bank-debit examples, see [[source-stripe-inapp-migrate-confirmation-tokens]] and [[source-stripe-nz-becs-migrate-from-processor]].

### November 2026 SetupIntent Update API

The [November 7 Update reference](https://docs.stripe.com/api/setup_intents/update) documents `POST /v1/setup_intents/{id}` and returns a SetupIntent. Supply `payment_method` to attach an existing method, an empty string to unset the field to null, or `payment_method_data` to create and set a method. Empty metadata values remove individual keys, and an empty `metadata` value removes all keys (raw lines 5–7, 18–23, 64–67 and 569–588).

With `customer` or `customer_account`, the method attaches to the corresponding Customer or Account on successful setup. Methods attached to a different owner of the corresponding type cannot be used. `attach_to_self` concerns the in-context Stripe Account's own money movement and cannot be `true` for Customer setup. `flow_directions` describes inbound use, outbound use or both (raw lines 369–382 and 558–567). See [[stripe-setup-intents#Ownership and payment method setup|SetupIntent ownership]].

`allowed_payment_method_types` constrains which types Stripe considers offering, and `excluded_payment_method_types` lists types to exclude. See the [[stripe-payment-intents#Server SDK 23.0.0 Endive Boundary|separate server SDK boundary]] for the version-specific request and response fields. The `2026-10-28.endive` secret-key example submits only a metadata change and shows a non-live `requires_payment_method` response with no latest attempt (raw lines 9–62, 69–70 and 387–388).

## Asynchronous capture

The 2026-04-19 and 2026-11-07 captures of [Asynchronous capture](https://docs.stripe.com/payments/payment-intents/asynchronous-capture) describe faster confirmation by finishing capture in the background. April's opening describes setting `capture_method=automatic_async` when confirming. Its opt-in text and Node example place it on PaymentIntent creation with `confirm=true`. November uses the same placement in a form-encoded `POST /v1/payment_intents` create-and-confirm example. Those examples establish the create request. The standalone confirm endpoint's schema is outside their scope. November's example `return_url` and omission of the earlier card array alone establish no new request requirement.

Both guides call `automatic_async` the default in the API version they describe as latest. The separate 2024-04-10 creation-default changelog documents the default when omitted and links a 2024-06-20 API reference. The async guide's **2022-11-15 or later** qualifier applies to the pictured PaymentIntent response and webhook `latest_charge` shape. It does not date the creation default.

A `succeeded` PaymentIntent and `captured: true` Charge can coexist with a null Charge `balance_transaction`. The initial attached Charge in the API response and the `charge.succeeded` and `payment_intent.succeeded` events can lack that data. November explicitly requires handling this case even when expanding `balance_transaction` directly or `latest_charge.balance_transaction`. Applicable Connect `application_fee` and `transfer` fields can also be deferred. The `charge.updated` example annotates those two fields for destination charges.

| Deferred data | Documented event |
| --- | --- |
| Charge `balance_transaction` | `charge.updated` |
| Applicable Connect application fee | `application_fee.created` |
| Applicable Connect transfer | `transfer.created` |

April's link text says `charge.updated` but links to `charge.created`. November corrects the destination to `charge.updated`. Both captures state a one-hour SLA for `charge.updated` after successful confirmation. The SLA covers that event only. The background capture, payment outcome, ledger field availability, settlement, and payout are separate. Manual capture and delayed payment-method processing have their own states.

- [[source-stripe-api-payment-intents-capture]] — Explicit PaymentIntent capture and its separate request and result boundaries.

- [[raw/stripe-changelog-2024-04-10-automatic-sync-default-paymentintents-2026-11-07]] — April 2024 historical PaymentIntent automatic_async create default.

## Detail Locators

- November implementation raw lines 22–107 and April lines 19–131 cover server creation, reuse, idempotency, scope of client-secret delivery, and server outcomes.
- November implementation raw lines 109–171 and April lines 133–211 cover future use, descriptors, and metadata lifecycle.
- November asynchronous capture raw lines 9–36 cover creation and handling absent expanded data. Lines 38–76 and 78–108 cover the displayed response version, deferred fields, and event guidance. April lines 8–28, 30–66, and 68–97 preserve the earlier samples and event link.
- November lifecycle raw lines 13–35 cover payment versus setup, authentication, the Dashboard status mapping route, version aliases, and object-specific states and cancellation. April lifecycle raw lines 10–86 cover the same Intent lifecycles in separate sections.
- April Setup Intents API raw lines 28–68 cover consent, agreements, and `usage`. April status-monitoring raw lines 62–166 cover webhook and next-action examples.

- The separate Setup Intents API guide covers no-charge setup in April raw lines 8–26 and November lines 9–27, consent and agreements in April lines 28–50 and November lines 29–51, and intended use, defaults and recovery in April lines 52–68 and November lines 53–69. The Node.js and cURL server creation examples are in April lines 70–78 and November lines 71–75.

## Related Pages

- [[stripe]] — Stripe company page
- [[stripe-payment-intents]] — PaymentIntents concept and version boundaries
- [[stripe-checkout]] — Checkout Sessions and client SDK distinctions
- [[stripe-radar]] — Radar rules and metadata
- [[source-stripe-api-tour]] — Stripe API tour overview

- [[source-stripe-api-payment-intents-list]] — List PaymentIntents using documented Customer, Account, date and cursor filters.

## Raw Sources

- [[raw/stripe-api-setup-intents-update-2026-12-29|December 29, 2026 · Update a SetupIntent]]

- [[raw/stripe-api-setup-intents-create-2026-12-29|December 29, 2026 · Create a SetupIntent]]

- [[raw/stripe-api-payment-intents-update-2026-12-29|December 29, 2026 · Update a PaymentIntent]]

- [[raw/stripe-api-payment-intents-retrieve-2026-12-29|December 29, 2026 · Retrieve a PaymentIntent]]

- [[raw/stripe-api-payment-intents-create-2026-12-29|December 29, 2026 · Create a PaymentIntent]]

- [[raw/stripe-payments-payment-intents-verifying-status-2026-12-29|December 29, 2026 · Payment status updates]]

- [[raw/stripe-payments-payment-intents-verifying-status-2026-11-07|payments/payment-intents/verifying-status · 2026-11-07]]

- [[raw/stripe-changelog-endive-2026-09-30-add-card-on-file-usage-indicators-2026-11-07|September 2026 preview card-on-file usage indicators]]
- [[raw/stripe-changelog-endive-2026-09-30-duplicate-reference-validation-for-india-pending-mandates-2026-11-07|September 2026 Endive India pending mandate duplicate references]]
- [[raw/stripe-changelog-dahlia-2026-05-27-transfer-data-destination-payment-description-and-metadata-2026-11-07|May 2026 destination payment description and metadata changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-card-present-capture-method-2026-11-07|November 17, 2025 Clover card-present PaymentIntent capture options changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-cs-add-excluded-payment-method-types-pi-2026-11-07|August 27, 2025 Basil PaymentIntent payment method exclusions changelog]]
- [[raw/stripe-api-setup-intents-cancel-2026-11-07|Cancel a SetupIntent API, captured 2026-11-07]]
- [[raw/stripe-api-setup-intents-create-2026-11-07|Create a SetupIntent API, captured 2026-11-07]]
- [[raw/stripe-api-setup-intents-retrieve-2026-11-07|Retrieve a SetupIntent API, captured 2026-11-07]]
- [[raw/stripe-api-setup-intents-update-2026-11-07|Update a SetupIntent API, captured 2026-11-07]]
- [[raw/stripe-api-payment-intents-create-2026-11-07|Create a PaymentIntent API, 2026-11-07]]
- [[raw/stripe-api-payment-intents-retrieve-2026-11-07|Retrieve a PaymentIntent API, 2026-11-07]]
- [[raw/stripe-api-payment-intents-update-2026-11-07|Update a PaymentIntent API, 2026-11-07]]
- [[raw/stripe-payments-paymentintents-lifecycle-2026-11-07|2026-11-07 Payment Intents and Setup Intents lifecycle guide]]
- [[raw/stripe-payments-setup-intents-2026-11-07|2026-11-07 Setup Intents API guide]]
- [[raw/stripe-payments-payment-intents-2026-11-07|2026-11-07 Payment Intents implementation guide]]
- [[raw/stripe-payments-payment-intents-asynchronous-capture-2026-11-07|2026-11-07 Asynchronous capture guide]]
- [[raw/stripe-payment-setup-intents-2025|2026-04-19 Payment Intents and Setup Intents lifecycle guide]]
- [[raw/stripe-setup-intents-api-2025|2026-04-19 Setup Intents API guide]]
- [[raw/stripe-async-capture-2025|2026-04-19 Asynchronous capture guide]]
- [[raw/stripe-payment-status-updates-2025|2026-04-19 payment status monitoring guide]]
- [[raw/stripe-payment-intents-api-2025|2026-04-19 Payment Intents implementation guide]]
