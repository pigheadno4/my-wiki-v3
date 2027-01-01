---
title: "Stripe Payment Intents"
type: concept
category: technology
tags: [stripe, payment-intents, elements, confirmPayment, useStripe, useElements, webhooks, off-session]
---

## Stripe Payment Intents

Stripe's Payment Intents API tracks attempts in custom payment flows. A single PaymentIntent can have several associated Charge records and at most one successful Charge. Reuse the Intent for a resumed cart or session and send a creation idempotency key to prevent duplicate Intent creation for a purchase. See [[source-stripe-payment-intents]].

## When to Use

| | Payment Intents API | Checkout Sessions API |
| --- | --- | --- |
| Control | Maximum — build everything yourself | Low coding — Stripe handles checkout concerns |
| Tax/shipping | Manual (Stripe Tax API) | Automatic (`automatic_tax`) |
| UI | Full custom via Elements + Appearance API | Full custom via Elements + Appearance API |
| Best for | Highly custom flows | Most integrations |

> **Recommendation.** Stripe recommends Checkout Sessions with the Payment Element for most integrations. The December 29 quickstart advises using Payment Intents only when explicitly requested because they require significantly more code. See [[source-stripe-payment-intents-quickstart#December 29, 2026 · Build an advanced integration with the Payment Intents API|December 29 guide]].

## Limitations vs Checkout Sessions

- **No built-in shipping-rate calculation or definition** — the 2026-04-21 Payment Intents guide describes calculating the shipping-inclusive total yourself or using Checkout Sessions; neither route is presented as the sole recommendation. See [[source-stripe-charge-shipping]].
- **No built-in tax** — must call Tax API separately and link calculations
- **No built-in discounts/coupons** — must calculate manually
- **Expiration and events**. The November comparison contrasts PaymentIntent payment-status events and merchant-owned checkout lifecycle with Checkout Session lifecycle events and automatic Session expiration. Checkout Sessions default to 24 hours, with `expires_at` configurable from 30 minutes to 24 hours after creation. Payment Intents has no automatic Checkout Session expiry. See [[source-stripe-accept-a-payment]] for the dated API comparison.

## Integration Design: 2×2 Decision Framework

Before building a Payment Intents integration, make two architectural choices:

### Decision 1 — When to Create the Intent

| Approach | Use when |
| --- | --- |
| **Deferred** | Render Payment Element first, then create and confirm the PaymentIntent or SetupIntent on customer submission. Useful for multi-page checkout or changing amounts. |
| **Eager** | Create the PaymentIntent or SetupIntent before loading checkout, then initialize Elements with that Intent’s client secret. The April 2026 guide recommends this for static checkout. |

**Why deferred matters**: Amount changes affect payment method eligibility. Deferring avoids syncing the Intent with every client-side change.

### Decision 2 — Where to Confirm the Intent

| Approach | Use when |
| --- | --- |
| **Client-side** | When server control at confirmation is unnecessary, use the client SDK. It handles supported next actions such as 3D Secure and localizes errors. The rest of the integration can still use a backend. |
| **Server-side** | Run pre-confirmation business logic, such as applying payment method restrictions or adjusting application fees, then confirm immediately. Handle any returned next actions manually or through an SDK. In the linked web PaymentIntent example, use `stripe.handleNextAction` for required customer action. |

Check the resulting Intent state. Confirmation can leave customer action pending, and setup success differs from a completed payment.

- [[source-stripe-api-payment-intents-confirm]] — November 2026 Confirm API reference for automatic and manual confirmation, next actions and request precedence.

## Core Flow

1. **Server**: `stripe.paymentIntents.create({ amount, currency, automatic_payment_methods: { enabled: true } })` → returns `client_secret`
2. **Client**: initialize `Elements` provider with `clientSecret`
3. **Client**: `stripe.confirmPayment({ elements, confirmParams: { return_url } })` — redirects for bank auth; immediate error for card declines
4. **Return page**: In the dated Stripe.js quickstart, Stripe.js appends `payment_intent_client_secret` for `stripe.retrievePaymentIntent` and status messaging. Use verified server events for fulfillment. Keep the secret out of logs and merchant-built URLs.

- [[source-stripe-payment-intents#Create a PaymentIntent API]] — November 2026 Create API reference for combined confirmation, method scope and Customer or Account ownership.
- [[source-stripe-payment-intents#Retrieve a PaymentIntent API]] — November 2026 Retrieve API scope for secret-key reads and the restricted publishable-key response.
- [[source-stripe-payment-intents#Update a PaymentIntent API]] — November 2026 Update API reference for changing method or amount and when to reconfirm.

- [[source-stripe-js|Stripe.js browser reference]] — Browser confirmation, retrieval and next-action locators for direct PaymentIntents.

## Client Setup (React)

```js
import { loadStripe } from "@stripe/stripe-js";
import { Elements } from "@stripe/react-stripe-js";
import { PaymentElement, useStripe, useElements } from "@stripe/react-stripe-js";

// Provider
<Elements options={{ clientSecret, appearance, loader: 'auto' }} stripe={stripePromise}>
  <CheckoutForm />
</Elements>

// In form component
const stripe = useStripe();
const elements = useElements();
await stripe.confirmPayment({ elements, confirmParams: { return_url, receipt_email } });
```

- [[source-stripe-js]] — November 2026 Stripe guide — Stripe.js reference.

- The [[source-stripe-js-payment-intents|Stripe.js Payment Intents browser chapter]] covers the direct confirmation inputs, shipping and billing precedence, method-specific actions, and bank verification.

## PaymentIntent Statuses

| Status | Meaning |
| --- | --- |
| `requires_payment_method` | Attach a payment method. A failed attempt returns the PaymentIntent to this state for retry. The Dashboard label **Failed** alone does not uniquely identify the API state. For example, it can also appear on a canceled Intent from a failed invoice flow when the latest charge failed. See [[source-stripe-payment-intents#December 29, 2026 · Payment status updates|December 29 guide]]. |
| `requires_confirmation` | Awaiting confirmation |
| `requires_action` | The customer must take an additional step. Examples include 3DS and redirects. |
| `processing` | Processing (e.g., bank debit) |
| `requires_capture` | An uncaptured PaymentIntent is ready for capture. See [[source-stripe-api-payment-intents-capture]]. |
| `succeeded` | Payment complete |
| `canceled` | Canceled |

When reading an associated Charge, use the November 2026 [[source-stripe-api-charges-object#Authorization, capture, refunds and balance|Charge object reference]] for its own fields. Charge `paid: true` can also indicate successful authorization for later capture. `captured` and `amount_captured` carry separate capture information.

- [[source-stripe-api-payment-intents-cancel]] — November 2026 Cancel API reference for eligible states, repeat-cancel errors and the Checkout-linked `requires_capture` exception.

For manual confirmation, completing a required customer action returns the intent to `requires_confirmation` for explicit server reconfirmation. The November API reference documents a variable confirmation limit that can cancel the intent. [[source-stripe-api-payment-intents-confirm]]

The November 2026 [[source-stripe-api-payment-intents-object|PaymentIntent object reference]] says that any later update clears `last_payment_error`. `latest_charge` remains null until confirmation is attempted. Use the intent status for its outcome, and the Charge or Payment Record references to inspect those separate resources.

- [[source-stripe-api-payment-intents-verify-microdeposits]] — November 2026 PaymentIntent verification endpoint and input formats.

- [[source-stripe-api-payment-intents-object#November 2022 PaymentIntent charges field removal|November 2022 PaymentIntent charges field removal]] — Dated PaymentIntent response migration from `charges` to the `latest_charge` lookup.

## Webhook Events

> [!warning] Contradiction
> The November 7 intent-first guide generally advises waiting for verified payment success. It allows merchants to consider earlier fulfillment of digital goods during processing. A processing payment can still fail. See [[source-stripe-payments-accept-a-payment-intent-first]].


Listen server-side for reliability (clients can close browser):

- `payment_intent.succeeded` — fulfill order
- `payment_intent.processing` — show processing state (e.g. bank debit initiated)
- `payment_intent.payment_failed` — notify customer

**Delayed notification payment methods** (9 methods — funds not immediate): Bacs Direct Debit, Bank transfers, Boleto, Canadian pre-authorized debits, Konbini, OXXO, Pay by Bank, SEPA Direct Debit, ACH Direct Debit. For these, generally delay fulfillment until `payment_intent.succeeded` fires (may be days after `processing`).

- [[raw/stripe-api-payment-intents-2026-11-07]] — Payment Intents API family and event list. See the separate capture and bank-transfer guides for method-specific outcomes.

## Stripe Tax Integration

```js
const taxCalculation = await stripe.tax.calculations.create({...});
stripe.paymentIntents.create({
  amount: taxCalculation.amount_total,
  hooks: { inputs: { tax: { calculation: taxCalculation.id } } },
});
```

### Reuse a Terminal PaymentIntent on iOS

The [[stripe-terminal]] 6.2.0 example accepts the client secret for a backend-created Intent, calls `retrievePaymentIntent(clientSecret:)` and uses that Intent's amount and capture method. It skips local creation and proceeds to processing or separate collection and confirmation. This is a new example path, not a new retrieval API. See [[source-github-stripe-terminal-ios]].

### Terminal Android 6.2.0 payment data

Pass `AmountDetailsParameters` at creation and inspect `amountDetails.lineItems` on the created or retrieved Intent. The inline list can be incomplete; see [[stripe-payment-line-items]]. The Android model now documents nullable `hooks` and `paymentDetails`. These declarations alone do not establish which account features are enabled. See [[source-github-stripe-terminal-android#PaymentIntent items and error handling]].

## Save Payment Method

```js
// Save a compatible method for agreed off-session use only.
// Explicit setup_future_usage overrides checkbox saving.
// Do not combine it with payment_method_save_usage.
// If the customer declines, disable setup_future_usage on the server.
// With recorded consent for this use, set setup_future_usage to 'off_session'.
// Later, set off_session and confirm to true to attempt a new payment.
// Authentication without an applicable exemption can make the attempt fail.
```

The April and November 2026 Setup Intents guides separately describe no-charge setup. `SetupIntent.usage` uses `on_session` for customer-present-only reuse and `off_session` for off-session or mixed use. It defaults to `off_session`. Get an agreement for off-session charging and bring the customer back online if the issuer requires authentication on a later off-session card payment. See [[source-stripe-payment-intents#Saving a payment method|the Setup Intents guide summary]].

- [[stripe-setup-intents]] — Separate SetupIntent and SetupAttempt API references for payment-method setup.

## ConfirmationToken Metadata

`@stripe/stripe-js@9.15.0` adds `metadata?: MetadataParam` to `ConfirmationTokenCreateParams`, so typed web integrations can attach metadata while calling `stripe.createConfirmationToken({elements, params})`. The declaration documents a maximum of 50 keys and rejects unsupported value types at compile time. This is package-level TypeScript evidence; server persistence and Stripe-hosted runtime availability still require current API and product confirmation.

- [[source-stripe-js-confirmation-tokens|Stripe.js Confirmation Tokens]] documents metadata persistence, omission from the browser response and server retrieval.
- [[source-stripe-js-confirmation-tokens-create-confirmation-token|Create a ConfirmationToken with Elements]] documents the browser method’s merge and override rules, setup shipping restriction, and omission of token metadata from the frontend response.

## Server SDK 22.6.0 Type Boundary

`stripe@22.6.0` changes PaymentIntent and SetupIntent **response** `allowed_payment_method_types` to required-but-nullable; create/update/confirm request parameters remain optional. The allowlist enums add `touch_n_go`. ConfirmationToken gains required-but-nullable `metadata` in the server response type. These are versioned SDK contracts, not evidence of universal method availability or a newly mandatory request field. See [[source-github-stripe-node]].

## Stripe.js 10.0.0 Pay by Bank declaration

`@stripe/stripe-js@10.0.0` adds `confirmPayByBankPayment(clientSecret, data?, options?)`, returning `Promise<PaymentIntentResult>`. Data permits an existing PaymentMethod ID or new Pay by Bank data, with optional `return_url`; `handleActions: false` opts into merchant-managed authorization redirection. The method is declared on Stripe, but the new `CreatePaymentMethodPayByBankData` is not added to the standalone `CreatePaymentMethodData` union. Do not infer that every `createPaymentMethod({type: 'pay_by_bank'})` overload is now supported. These are declaration findings, not a newly launched payment method, eligibility or executed redirect/payment proof. Source: [[source-github-stripe-js]].

## Server SDK 23.2.0 Lodging and Car Rental Data

`stripe@23.2.0` adds `lodging_data` and `car_rental_data` under PaymentIntent `payment_details`, including typed create, confirm, update and capture inputs. This is a server-side data contract, not a claim that providing it guarantees interchange treatment or payment acceptance. See [[source-github-stripe-node]].

## Server SDK 23.1.0 Stored Credential Types

`stripe@23.1.0` adds separate `setup_credential_usage` and `stored_credential_usage` fields under PaymentIntent card options. These are versioned server declarations, not a guarantee of network availability or a substitute for buyer consent. See [[source-github-stripe-node]].

## Server SDK 23.0.0 Endive Boundary

`stripe@23.0.0` removes request `payment_method_types` from PaymentIntent create/update/confirm and SetupIntent create/update. The response field remains, and SetupIntent confirm is not included in that removal. Existing request `allowed_payment_method_types` adds `card_present` and `interac_present` enum values; do not mechanically rename every occurrence across APIs. PaymentIntent gains expandable `payment_record`, and BLIK gains off-session setup and mandate-expiration options. These are exact-version server contracts, not client confirmation support or payment-method eligibility. Source: [[source-github-stripe-node]].

The separate Endive REST changelog cited in [[source-stripe-payment-intents#Descriptor and metadata boundaries|the implementation guide]] says the linked `2026-09-30.endive` PaymentIntent Create endpoint rejects writable `payment_method_types` with HTTP 400 and `payment_method_types_no_longer_supported`. The stored property is read-only. Its Impact section also names `2026-08-26.preview`, leaving the first affected version unresolved.

- [[raw/stripe-changelog-endive-2026-09-30-card-present-and-interac-present-enum-values-for-allowed-payment-method-types-2026-11-07]] — 2026-09-30.endive reference. Dated card_present and interac_present allowlist enum support.

## Related Concepts

- [[stripe-elements]] — Stripe Elements (UI component library used with Payment Intents)
- [[stripe-checkout]] — Stripe Checkout (Checkout Sessions API — recommended alternative)

## Sources

- [[source-stripe-payment-intents#November 2026 · payments/payment-intents/verifying-status]] — November 2026 payment status guide covering conditional Dashboard mappings, Stripe.js outcome checks, server webhook fulfillment and Charge history.
- [[source-stripe-payment-intents-quickstart#November 2026 · payments/quickstart-payment-intents]] — November 7, 2026 web quickstart for deferred PaymentIntent creation, client confirmation, Next.js return handling and saved cards on Customers or customer-configured Accounts.

> [!warning] Contradiction
> The earlier quickstart initializes Elements with an existing Intent’s client secret. The November guide defers creation until form validation succeeds and supplies the secret at confirmation. See [[source-stripe-payment-intents-quickstart#November 2026 · payments/quickstart-payment-intents]].

- [[source-stripe-plan-integration-get-started-server-side-integration]] — November 2026 server-side integration guide covering authentication, request retries, saved payment methods, refunds, disputes and recommended webhook events.

- [[source-stripe-payments-flexible-payments]] — November 2026 overview comparing five flexible authorization and capture features and their stated availability under IC+ pricing.

- [[source-stripe-payments-accept-a-payment-intent-first]] — November 2026 intent-first web guide to server-created PaymentIntents, browser confirmation, saving precedence, wallet setup and method-specific returns. Verified success is the usual fulfillment trigger, with optional earlier fulfillment for digital goods while payment remains pending.
- [[source-stripe-payments-accept-a-payment-variant-28eac89300]] — The 2026-11-07 Android PaymentSheet guide covers server-created PaymentIntents, CustomerSession access, and app-side confirmation. It generally advises waiting for payment success before fulfillment but suggests considering earlier delivery of digital goods during processing.
- [[source-stripe-payments-accept-a-payment-variant-ddefdc6c31]] — November 7, 2026 native iOS PaymentSheet guide covering pre-created PaymentIntents, CustomerSession access, authentication returns and delayed payment outcomes. The guide generally advises waiting for success before fulfillment but allows merchants to consider earlier fulfillment of digital goods while payment is processing.
- [[source-stripe-payments-accept-a-payment-variant-bd83b80120]] — November 7, 2026 React Native PaymentSheet guide for server-created PaymentIntents, CustomerSession identity, iOS redirects and separate in-app confirmation. The guide generally defers fulfillment until success but allows merchants to consider earlier delivery of digital goods while payment is processing.
- [[source-stripe-payments-build-a-two-step-confirmation-legacy]] — November 7, 2026 historical guide to unsupported two-step web confirmation using a manually created PaymentMethod for review or validation before client-side PaymentIntent confirmation. Stripe recommends migration to Confirmation Tokens.
- [[source-stripe-payments-cards-save-and-reuse]] — November 7, 2026 card guide to credential-on-file usage types, consent and subsequent on-session and off-session payments with saved cards.


- [[source-stripe-api-tour]] — conceptual same-URL tour of PaymentIntent, PaymentMethod, Charge, and Event roles; its state sketch is simplified and its Charge/retry language is conditional.
- [[source-stripe-payment-intents]] — April and November 2026 combined reference for server creation and reuse, scoped client secrets, lifecycle and setup, and asynchronous capture. Async creation can leave Charge balance data unavailable even after confirmation and expansion. The sample response shape and creation default have separate version scopes.
- [[source-stripe-payment-methods]] — April and November Payment Methods API guides on pending orders, verified success for fulfillment, and possible later financial outcomes after PaymentIntent success
- [[source-stripe-payment-intents-quickstart]] — Full quickstart: server setup, Elements wiring, confirmPayment, return page, Stripe Tax, email receipts, off-session charging
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents comparison matrix
- [[source-stripe-payment-element-design-integration]] — April 2026 Checkout Sessions and Payment Intents paths, including separate initialization and Intent creation/confirmation choices. The November capture is variant navigation.
- [[source-stripe-migrate-payment-methods-dashboard]] — Migrate to Dashboard payment methods: remove payment_method_types, Google Pay disabled by default, delayed notification PM list + webhook pattern
- [[source-stripe-payment-element-customize-payment-methods]] — April 21 versus November 7, 2026 PaymentIntent-create guide wording for manual method selection (`payment_method_types` versus `allowed_payment_method_types`), plus browser versus server card-filtering policy scope; read alongside the exact-version `stripe@23.0.0` request boundary above
- [[source-stripe-checkout-dynamic-amounts]] — April 21, 2026 full guide: PaymentIntents amount updates require trusted server calculation and client refresh; its wording says post-confirmation increases **generally** are not possible, without specifying exceptions. It separately documents Checkout Sessions `runServerUpdate`/server line-item changes and Session completion/expiry checks, which must not be applied as PaymentIntent fields. The November 7 capture is only a Checkout Sessions/Payment Intents variant index and does not verify current implementation or lifecycle behavior.
- [[source-stripe-email-receipts]] — April 22, 2026 advanced Payment Intents guide. It describes `receipt_email` as additional in that integration, and covers localization, updating receipt data through the Charge, and routing invoicing to Stripe Billing.
- [[source-stripe-receipts]] — May and November 2026 receipts overview with `Charge.receipt_url`, receipt link expiry, live successful-payment `receipt_email`, and dated PDF and test-email guidance.
- [[source-stripe-auth-and-capture]] — April and November 2026 guide to manual capture, Charge card expiry, eligible multicapture and method-specific windows. November adds private-preview timing controls and changes the mixed card/SEPA Direct Debit create example. See the separate versioned API and SDK evidence above.
- [[source-stripe-payment-element-migration]] — Migration guide: CardElement → PaymentElement, elements.submit() pattern, 11 Elements options, ConfirmationToken migration
- [[source-stripe-two-step-confirmation]] — Two-step web checkout: submit deferred Payment Element details, create a ConfirmationToken for review or validation, optionally calculate tax, create a server PaymentIntent, then confirm from the client. The 2026-11-07 guide adds scoped zero-amount US-bank microdeposit suppression and lists `allowedPaymentMethodTypes` where the 2026-05-11 table listed `paymentMethodTypes`; the source preserves the dated save-warning conflict and Account/Customer conditions.
- [[source-stripe-accept-payment-deferred]] — Deferred intent: retained 2026-05-11 guide covers payment, setup, and subscription modes; render Element before server-side Intent or Subscription creation, submit before branch-specific confirmation, and update displayed amounts when needed. The 2026-11-07 canonical capture is a variant index, not current implementation evidence.
- [[source-stripe-finalize-payments-server]] — Server-side confirmation: the retained 2026-05-11 web guide covers payment, setup, and subscription variants with ConfirmationToken and branch-specific Intent handling; its SDK minimums and limitations remain dated. The 2026-11-07 canonical capture supplies variant navigation only, not refreshed implementation behavior.
- [[source-github-stripe-js]] — package-qualified Stripe.js loader and declaration history through `@stripe/stripe-js@9.15.0`, including ConfirmationToken metadata typing
- [[source-stripe-payments-without-auth]] — Stripe's May and November 2026 guides describe a synchronous Card Element path for businesses accepting only US- or Canadian-issued cards. Use `error_on_requires_action` and handle immediate post-payment tasks after `succeeded` without a webhook in this path. Stripe recommends webhooks for the global integration.
- [[source-stripe-legacy-apis]] — April and November 2026 existing Charges migration, Charge read compatibility and the scoped November creation notice. Includes saved-method attachment, the create API fallback and historical Payment Request Button version limits. The separate same-URL Sources transition evidence distinguishes server-verified Intent outcomes, Checkout Session completion and retained Charge events.
- [[source-stripe-migrate-basic-card-integration]] — May and November 2026 guides to handling issuer-requested authentication in the basic card flow. With `confirmation_method=manual`, successful `handleCardAction` leaves `requires_confirmation`; re-confirm the same PaymentIntent on the server within one hour and verify payment success. See the source for dated request examples and sandbox qualifications.

- [[source-stripe-legacy-apis#Charges API create and capture deprecation|Standalone Charges Create and Capture]] — November 2026 Charges API reference for their deprecation and Charge event meanings.
- [[source-stripe-legacy-apis#Capture a legacy Charge API|Capture a legacy Charge API]] — November 2026 endpoint reference for the deprecated Charge-level capture method and its errors.
- [[source-stripe-legacy-apis#Create a legacy Charge API|Create a legacy Charge API]] — November 2026 endpoint reference for the deprecated direct Charge creation and its capture setting.
- [[source-stripe-api-charges-list|List Charges]] — November 2026 API reference for listing Charges created by a PaymentIntent ID and interpreting empty lists.
- [[source-stripe-legacy-apis#Update a Charge API|Update a Charge API]] — November 2026 endpoint reference for Charge-level receipt email and conditional field updates.
- [[source-stripe-api-confirmation-tokens-test-create|Create a Test ConfirmationToken]] — November 2026 server-side test-mode helper for integration tests.

- [[source-stripe-api-payment-intents-list]] — November 2026 List API reference for Customer and customer-account filters, creation time and cursors.
- [[source-stripe-api-payment-intents-object]] — November 2026 object reference for compatible methods, Customer and Account fields, diagnostics and related Charge and Payment Record IDs.

- [[source-stripe-payment-intents#August 2025 Basil PaymentIntent payment method exclusions|August 2025 Basil PaymentIntent payment method exclusions]] — August 2025 Basil changelog for transaction-level method exclusions on PaymentIntent Create and the object.

- [[source-stripe-get-started-account-statement-descriptors#Card, non-card and subscription overrides]] — November 2026 guide to card suffixes and non-card statement descriptor overrides.

## December 2026 documentation

- [[source-stripe-js-deprecated-confirm-payment-intent#December 29, 2026 · Confirm a Payment Intent|Confirm a Payment Intent]] — December 29, 2026 Stripe.js reference for the non-Element `confirmPaymentIntent` variant, the `dahlia` error and migration to `confirmCardPayment` with manual next actions.
- [[source-stripe-js-deprecated-confirm-payment-intent-element#December 29, 2026 · Confirm a Payment Intent with an Element|Confirm a Payment Intent with an Element]] — December 29, 2026 Stripe.js reference for the deprecated `confirmPaymentIntent` Element overload, the `dahlia` error and migration to `confirmCardPayment` with manual next-action handling.
- [[source-stripe-js-deprecated-handle-card-payment#December 29, 2026 · Handle card payment|Handle card payment]] — December 29, 2026 Stripe.js reference for the existing-card `handleCardPayment` variation, its `dahlia` error and migration to `confirmCardPayment`.
- [[source-stripe-js-deprecated-handle-card-payment-element#December 29, 2026 · Handle card payment with an Element|Handle card payment with an Element]] — December 29, 2026 Stripe.js reference for the legacy `handleCardPayment` Element overload, its `dahlia` error and migration to `confirmCardPayment`.
- [[source-stripe-js-deprecated-handle-fpx-payment#December 29, 2026 · Handle an FPX payment|Handle an FPX payment]] — December 29, 2026 Stripe.js browser reference for legacy FPX confirmation with a positional `fpxBank` Element and the `handleFpxPayment` error starting in `dahlia`.
- [[source-stripe-js-payment-intents#December 29, 2026 · Payment Intents|Payment Intents]] — December 29, 2026 Stripe.js browser reference for PaymentIntent confirmation, method-specific options and errors, bank verification and next actions.
- [[source-stripe-js-payment-intents-confirm-affirm-payment#December 29, 2026 · Confirm an Affirm payment|Confirm an Affirm payment]] — December 29, 2026 Stripe.js reference for `stripe.confirmAffirmPayment`, account-specific shipping requirements and authorization redirects.
- [[source-stripe-boleto-accept-payment#December 29, 2026 · Confirm a Boleto payment|Confirm a Boleto payment]] — December 29, 2026 Stripe.js browser reference for `stripe.confirmBoletoPayment` and the `handleActions` voucher display default.
- [[source-stripe-js-payment-intents-confirm-wechat-pay-payment#December 29, 2026 · Confirm a WeChat Pay payment|Confirm a WeChat Pay payment]] — December 29, 2026 Stripe.js web reference for confirming a WeChat Pay PaymentIntent with an attached PaymentMethod ID and the `web` client setting.

- [[source-stripe-legacy-apis#December 29, 2026 · Migrate to the Payment Intents API|Migrate to the Payment Intents API]] — December 29, 2026 Stripe web guide to migrating existing card payments and saved-card flows from Charges to Payment Intents and Setup Intents.
- [[source-stripe-legacy-apis#December 29, 2026 · Charges versus Payment Intents APIs|Charges versus Payment Intents APIs]] — December 29, 2026 Stripe Charges versus Payment Intents guide to migrating `Charge` readers and interpreting card brand values.
- [[source-stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support#December 29, 2026 · Adds support for specifying card-on-file usage when saving or charging cards|Adds support for specifying card-on-file usage when saving or charging cards]] — Stripe `2026-10-28.endive` API changelog for card-on-file usage declarations when saving cards and charging saved cards off-session.

- [[source-stripe-save-during-payment-elements#December 29, 2026 · Save a customer's payment method when they use it for a payment|Save a customer's payment method when they use it for a payment]] — December 29, 2026 Stripe web guide to saving a payment method during a Payment Intents purchase with the Payment Element and charging it later.

- [[source-stripe-api-confirmation-tokens#December 29, 2026 · Confirmation Tokens|Confirmation Tokens]] — December 29, 2026 Stripe REST overview of `ConfirmationToken` use for server-side Intent confirmation and the 12-hour lifetime of unused tokens.
- [[source-stripe-api-confirmation-tokens-object#December 29, 2026 · The Confirmation Token object|The Confirmation Token object]] — December 29, 2026 Stripe REST object reference for the 12-hour expiry of unused `ConfirmationToken` objects used for PaymentIntent or SetupIntent confirmation.
- [[source-stripe-payment-intents#December 29, 2026 · Create a PaymentIntent|Create a PaymentIntent]] — December 29, 2026 Stripe PaymentIntent Create REST reference for combined confirmation, Vipps exclusions and card statement descriptor overflow, with a `2026-12-16.endive` example.
- [[source-stripe-payment-intents#December 29, 2026 · Retrieve a PaymentIntent|Retrieve a PaymentIntent]] — December 29, 2026 Stripe Retrieve a PaymentIntent REST reference for secret-key retrieval and restricted client-side reads with a publishable key.
- [[source-stripe-payment-intents#December 29, 2026 · Update a PaymentIntent|Update a PaymentIntent]] — December 29, 2026 Stripe PaymentIntent Update REST reference for reconfirmation, Vipps exclusions and card statement descriptor limits.

- [[source-stripe-payment-intents#December 29, 2026 · Payment status updates|Payment status updates]] — December 29, 2026 Stripe PaymentIntent status guide for checking Dashboard labels and fulfilling orders on the server after `payment_intent.succeeded`.
- [[source-stripe-payment-intents-quickstart#December 29, 2026 · Build an advanced integration with the Payment Intents API|Build an advanced integration with the Payment Intents API]] — December 29, 2026 Stripe web quickstart for creating a PaymentIntent after Payment Element validation and confirming it in the browser.
- [[source-stripe-receipts#December 29, 2026 · Receipts and paid invoices|Receipts and paid invoices]] — December 29, 2026 Stripe receipts guide for platforms sending their own direct-charge receipts. Omit the payment’s receipt email and ensure the connected account has **Successful payments** off.

- [[source-stripe-api-payment-intents-object#December 29, 2026 · The PaymentIntent object|The PaymentIntent object]] — December 29, 2026 Stripe PaymentIntent object reference for compatible payment methods, Vipps exclusions and sandbox `livemode` interpretation.
- [[source-stripe-api-payment-intents-confirm#December 29, 2026 · Confirm a PaymentIntent|Confirm a PaymentIntent]] — December 2026 Stripe PaymentIntent Confirm API reference for automatic and manual confirmation, retry limits and excluding Vipps from a payment.
- [[source-stripe-api-payment-intents-capture#December 29, 2026 · Capture a PaymentIntent|Capture a PaymentIntent]] — December 2026 Stripe PaymentIntent capture API reference covering `requires_capture`, capture amounts, multicapture and card statement descriptor fallback.

- [[source-stripe-payments-accept-a-payment-variant-ddefdc6c31#December 29, 2026 · Accept a payment|Accept a payment]] — December 29, 2026 native iOS mobile PaymentSheet guide for server-created PaymentIntents, optional SwiftUI FlowController confirmation and delayed payment outcomes.
- [[source-stripe-payments-accept-a-payment-variant-28eac89300#December 29, 2026 · Accept a payment|Accept a payment]] — Android mobile PaymentSheet guide for server-created PaymentIntents with or without saved payment methods
- [[source-stripe-payments-accept-a-payment-variant-bd83b80120#December 29, 2026 · Accept a payment|Accept a payment]] — December 29, 2026 React Native mobile PaymentSheet guide for server-created PaymentIntents, CustomerSession credentials and optional separate in-app confirmation.
- [[source-stripe-two-step-confirmation#December 29, 2026 · Build two-step confirmation|Build two-step confirmation]] — December 2026 Stripe web guide to reviewing Payment Element details and calculating tax with a ConfirmationToken before PaymentIntent confirmation.
- [[source-stripe-payments-without-auth#December 29, 2026 · Card payments without bank authentication|Card payments without bank authentication]] — Stripe’s December 2026 guide to synchronous US and Canadian card payments explains the card-only PaymentIntent restriction for `error_on_requires_action`.
- [[source-stripe-get-started-account-statement-descriptors#December 29, 2026 · Statement descriptors|Statement descriptors]] — December 2026 Stripe statement descriptor guide covering Latin card suffix validation, truncation and post-payment verification.

- [[source-stripe-payments-build-a-two-step-confirmation-legacy#December 29, 2026 · Build two-step confirmation|Build two-step confirmation]] — Stripe’s December 29, 2026 legacy guide to unsupported two-step web confirmation, order review and the server-side ConfirmationToken alternative for BLIK.

- [[source-stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable#December 29, 2026 · Makes microdeposit arrival dates nullable|Makes microdeposit arrival dates nullable]] — Stripe API `2026-11-18.preview` release note on nullable microdeposit arrival dates for PaymentIntents and SetupIntents and how to migrate.
