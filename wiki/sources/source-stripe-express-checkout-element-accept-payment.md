---
title: "Accept a Payment with the Express Checkout Element"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/elements/express-checkout-element/accept-a-payment"
raw_files:
  - "stripe-js-elements-object-express-checkout-element-shippingratechange-event-2026-12-29.md"
  - "stripe-js-elements-object-express-checkout-element-shippingaddresschange-event-2026-12-29.md"
  - "stripe-elements-express-checkout-element-accept-a-payment-2026-12-29.md"
  - "stripe-elements-express-checkout-element-accept-a-payment-2026-11-07.md"
  - "stripe-js-elements-object-express-checkout-element-shippingaddresschange-event-2026-11-07.md"
  - "stripe-js-elements-object-express-checkout-element-shippingratechange-event-2026-11-07.md"
  - "stripe-express-checkout-element-accept-payment-2025.md"
tags: [stripe, elements, express-checkout, apple-pay, google-pay, paypal, link, klarna, amazon-pay, checkout-sessions, payment-intents, integration-guide, connect]
---

## December 29, 2026 · Shippingratechange event

The December 29, 2026 Stripe.js reference documents `applePay.deferredPaymentRequest` in the Express Checkout Element’s `shippingratechange` resolve payload. When a customer selects a new shipping rate, developers using ordinary Elements call `resolve(payload)` for a valid rate or `reject()` for an invalid one.

- Register `expressCheckoutElement.on('shippingratechange', handler)` and read the selected `shippingRate` from the event. Elements with Checkout Sessions cannot use this event. Manage rate changes through the Checkout Session, which you can update on the server after the customer completes payment (lines 7–24, 100–111).
- For deferred Apple Pay billing, `deferredBilling.amountType` indicates whether the amount is known at request time. Setting it to `final` displays the configured amount on the payment sheet. Supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if using either. Use a tz database identifier for the time zone (lines 45–60).
- The first rate in `resolve` payload `shippingRates` is the default. PayPal displays only the first 10. For both supplied and selected rates, Stripe recommends an object for `deliveryEstimate` but also allows a string. Each supplied minimum or maximum value must be greater than zero. An empty bound leaves that side of the range open (lines 75–99, 102–124).

November 7, 2026 listed recurring and automatic reload requests under `resolve` → `applePay` (lines 23–52). December 29, 2026 shortens those descriptions and adds `deferredPaymentRequest`, including the payment date, amount display and paired cancellation fields (lines 23–68). Both captures exclude Elements with Checkout Sessions and retain the same rate validation callbacks, first-rate default and PayPal display limit (November 7 lines 9–24, 59–62, 84–87 and December 29 lines 9–24, 75–78, 100–103). The addition documents a payload option without establishing a rollout date or a new default.

Evidence — [[raw/stripe-js-elements-object-express-checkout-element-shippingratechange-event-2026-12-29|Shippingratechange event, December 29]] · Shippingratechange event, lines 7–24 for registration and integration scope, 25–68 for Apple Pay requests, 69–99 for line items and supplied shipping rates, and 100–124 for rejection and the selected rate.

## December 29, 2026 · Shippingaddresschange event

The December 29, 2026 Stripe.js reference documents `applePay.deferredPaymentRequest` in the Express Checkout Element’s `shippingaddresschange` resolve payload. Developers handling a customer’s new shipping address call `resolve(payload)` for a valid address or `reject()` for an invalid one.

- Register `expressCheckoutElement.on('shippingaddresschange', handler)` for ordinary Elements. Elements with Checkout Sessions cannot use this event. Manage shipping address changes through the Session, which you can update on the server after the customer completes payment (lines 7–24, 100–101).
- For deferred Apple Pay billing, `deferredBilling.amountType` indicates whether the amount is known at request time. Setting it to `final` displays the configured amount on the payment sheet. Supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if using either. The time zone uses a tz database identifier (lines 45–60).
- The first supplied shipping rate is the default. PayPal displays only the first 10. Browsers may redact address fields before confirmation. The full address appears on the separate `confirm` event after the customer confirms the purchase in the browser’s payment interface (lines 75–78, 104–114).

November 7, 2026 listed recurring and automatic reload requests under `resolve` → `applePay` (lines 23–52). December 29, 2026 shortens those descriptions and adds `deferredPaymentRequest`, including deferred billing, payment-sheet amount display and paired cancellation fields (lines 23–68). Both captures exclude Elements with Checkout Sessions and retain the same address validation callbacks (November 7 lines 9–24, 84–85 and December 29 lines 9–24, 100–101). The addition documents a payload option without establishing its rollout date or a new default.

Evidence — [[raw/stripe-js-elements-object-express-checkout-element-shippingaddresschange-event-2026-12-29|Shippingaddresschange event, December 29]] · Shippingaddresschange event, lines 7–24 for registration and integration scope, 25–68 for Apple Pay request options, 69–99 for line items and shipping rates, and 100–114 for rejection and address privacy.

## December 29, 2026 · Accept a payment with the Express Checkout Element

The December 29, 2026 guide shows web developers how to accept one-click payments with the Express Checkout Element and Payment Intents. Stripe recommends collecting payment details before creating the Intent and directs Checkout Sessions users to a separate guide.

- Serve checkout over HTTPS in development and production, register the domain in sandbox and live mode, and set `allow="payment *"` on any enclosing iframe. Load Stripe.js directly from `js.stripe.com`. Apple Pay and PayPal need additional setup. Button display depends on enabled methods, country, browser, device and wallet configuration (lines 10–16, 35–39, 89–95, 562–569, 998).
- Dashboard settings govern methods by default. To restrict them, set `allowedPaymentMethodTypes` on deferred Elements or `allowed_payment_method_types` on an Intent created before rendering. Link requires both `link` and `card` in an explicit list. Inspect `paymentMethods` on `availablepaymentmethodschange` for displayed buttons (lines 61–83, 508–526).
- Set `mode` and `currency`, plus `amount` for payment or subscription mode. Match equivalent Elements and Intent options. Klarna does not support `setupFutureUsage` here. Request `emailRequired` for wallet email. If phone is required and unavailable, PayPal stays hidden. Resolve or reject each shipping change event you handle. Browsers may redact addresses until browser confirmation (lines 164–185, 204–216, 243–257, 281–322).
- In the deferred `confirm` handler, submit Elements and stop on error. Have the server determine the charge and create a PaymentIntent matching the displayed amount and currency. Use its client secret with `stripe.confirmPayment` and a `return_url`. Handle immediate errors. Setting `redirect` to `if_required` limits redirects to redirect-based methods. An optional ConfirmationToken for server validation must be used immediately to confirm a PaymentIntent or SetupIntent (lines 649–703, 794–798, 878–933).
- Amazon Pay, Klarna and PayPal decline confirmation amounts that differ from the customer’s pre-authorization. Wallet billing values take precedence over `confirmParams.payment_method_data.billing_details`. Supplied values fill only missing fields. Read wallet details from `confirm` event `billingDetails` (lines 884–888).
- Test each method before going live. Keep real user data out of sandbox Link accounts. India-based Stripe accounts lack Google Pay support. For accounts outside India, users with Indian IP addresses can test Google Pay in a sandbox but cannot use it live. Apple Pay never displays for Indian IP addresses in either mode (lines 996–1019).
- Connect platforms creating direct charges or adding the token to a customer on the connected account must set `stripeAccount` on the frontend Stripe instance before creating the Element and register every display domain. `2026-12-16.endive` is the example API version. The guide describes `customPaymentMethods` without establishing general availability. Disclose Stripe’s interaction data collection and obtain necessary rights and consents (lines 1417–1440).

November 7, 2026 retained the one-click payment description and offered only an index linking Checkout Sessions and Payment Intents variants (lines 5–14). December 29, 2026 retains that purpose, gives the Payment Intents implementation directly and links a separate Checkout Sessions guide (lines 5–12, 29–39). Developers can now find wallet billing precedence, confirmation requirements and the Google Pay sandbox exception for Indian IP addresses with non-Indian accounts at this URL (lines 794–798, 880–933, 1017–1019). The November index supplied no corresponding rules to compare. The edit establishes documentation coverage, without dating a service change or removing Checkout Sessions.

Evidence — [[raw/stripe-elements-express-checkout-element-accept-a-payment-2026-12-29|Accept a payment with the Express Checkout Element, December 29]] · December 29, 2026 lines 29–83 for integration scope and method selection, 85–233 for Elements setup, 235–569 for wallet details and events, 649–994 for token creation and payment confirmation, 996–1415 for testing, and 1417–1440 for Connect, custom buttons and disclosure.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The 2026-04-21 capture is a combined Express Checkout Element integration guide for Checkout Sessions API and Payment Intents API. The 2026-11-07 capture of this base URL is an index pointing to those two variants, without their detailed contents. The apparent deletion of detailed instructions in the diff is a navigation split, not evidence that wallet methods, options, test values, or API behavior were deprecated or remain currently available. All technical instructions below are historical claims from the April guide; current variant behavior needs separately captured variant bodies.

## Method configuration and availability in the 2026-04-21 guide

Both paths default to the Stripe Dashboard payment-method settings. Explicit method lists are **optional overrides**, not universally required. For Checkout Sessions, set `payment_method_types` on the Session if overriding. For Payment Intents, use `paymentMethodTypes` on deferred Elements options or `payment_method_types` on an Intent created before Elements. The historical guide's method tables differ:

| Method | Checkout Sessions API | Payment Intents API | Types when explicitly configured |
| --- | --- | --- | --- |
| Apple Pay | Listed | Listed | `card` |
| Google Pay | Listed | Listed | `card` |
| Link | Listed | Listed | `link` and `card` |
| PayPal | Listed | Listed | `paypal` |
| Amazon Pay | Listed | Listed | `amazon_pay` |
| Klarna | Not listed in that variant's table | Listed | `klarna` |

A method's appearance still depends on account and payment-method settings, country, domain registration, device, browser, and a suitable customer wallet. The guide says the `ready` event's `availablePaymentMethods` indicates which buttons actually display. This table is not a claim of current eligibility or that both paths support the same six methods.

## Checkout Sessions API path (historical)

The server creates a Checkout Session with line items, `mode: 'payment'`, `ui_mode: 'elements'`, and a return URL. Its **Session client secret** goes to the client for `stripe.initCheckoutElementsSdk({ clientSecret })`; the client creates and mounts the Express Checkout Element. In the HTML/JS flow, `checkout.loadActions()` must return success before its `actions.confirm({ expressCheckoutConfirmEvent: event })` is called from the Element's `confirm` event. The React variant uses `CheckoutElementsProvider`, `useCheckout()`, and `ExpressCheckoutElement` from `@stripe/react-stripe-js/checkout`. Optional Session settings in the older guide include phone collection, shipping collection and options, and automatic tax; these are options, not universal prerequisites.

## Payment Intents API path (historical)

The older guide recommends **collecting payment details before creating an Intent within this path**. That is an ordering preference, not a ranking of Checkout Sessions over Payment Intents. Initialize deferred Elements with `mode`, `amount`, and `currency`, then mount the Express Checkout Element. The server must decide the actual charge amount, create the PaymentIntent with matching amount and currency, and return **that PaymentIntent's** client secret. A concise order for the guide's deferred flow is:

1. In the Element's `confirm` handler, call `elements.submit()` and stop on its error.
2. Call the server's Intent-creation endpoint; the server determines the amount and returns `client_secret` for its PaymentIntent.
3. Call `stripe.confirmPayment({ elements, clientSecret, confirmParams: { return_url } })` with that returned secret, then handle immediate errors and later payment status appropriately.

The historical guide also shows a distinct ConfirmationToken route for server validation: submit Elements, create the token, create an Intent server-side, then use its client secret and the token to confirm. It is a separate option, not a missing step in the ordinary deferred-Intent route. The guide says the PaymentIntent amount must match the amount presented through Elements; for Amazon Pay, Klarna, and PayPal, confirmation must match the buyer's pre-authorized amount. A `confirmPayment` call or browser animation alone does not prove final settlement.

### Elements options

In the older Payment Intents variant, `mode` and `currency` are required Elements options; `amount` is required for payment and subscription modes. Optional settings include `setupFutureUsage` (not supported for Klarna here), `captureMethod`, `onBehalfOf` for Connect, `paymentMethodTypes`, `paymentMethodCreation`, and `paymentMethodOptions`. Equivalent Elements options and Intent parameters must match or errors can result. The guide's options table and schema details are at historical raw lines 604–629.

## Customer details, wallet events, and tests

The historical Payment Intents variant can request payer email and phone, shipping address and rates, and line items. `billingAddressRequired` defaults to true unless one of the guide's specified shipping, payer, Apple Pay, line-item, or business options is supplied. PayPal normally omits billing address beyond country and phone; if required details are unavailable, the PayPal button is hidden. A browser may anonymize the shipping address before confirmation. If handling `shippingaddresschange` or `shippingratechange`, the handler must resolve or reject; a rate change can update the Elements amount. The `cancel` example resets the amount. The `ready` event can support a fallback UI when no wallet button is available. Apple Pay merchant-token options are documented for recurring, deferred, or auto-reload use cases, not automatically enabled by mounting the Element.

The April guide's sandbox tables include Link OTPs (any other six digits succeed; `000001`, `000002`, and `000003` are error cases), wallet testing and domain/browser prerequisites, Amazon Pay test-card outcomes, and Payment Intents-path Klarna country test data. These are **sandbox fixtures**, not live approvals or current country support. It says Google Pay and Apple Pay cannot be tested from an Indian IP address, even for a non-Indian Stripe account. The detailed fixtures remain in the historical raw, not in the November index.

### November 2026 standard Elements shipping address event

With ordinary, Intent-based Express Checkout, register `expressCheckoutElement.on('shippingaddresschange', handler)` to handle a new address chosen in the payment interface. The event is unavailable for Elements with Checkout Sessions, where shipping address changes are managed through the [[source-stripe-js-custom-checkout-session-object#Display amounts, taxes and shipping|Checkout Session]]. The dated event reference describes updating the Session on the server after the customer completes payment as its alternative to this browser callback. See raw lines 5–24.

For a valid address, call `resolve(payload)`; for an invalid address, call `reject()`. Resolve can include supported line items, Apple Pay recurring or automatic-reload options, and shipping rates. The first rate is the default and PayPal displays only the first ten. See raw lines 23–85.

Browsers may redact the address before confirmation. The archive gives a US example with city, state, and ZIP only. The full shipping address appears on the separate `confirm` event after confirmation in the browser's payment interface. See raw lines 86–98.

### November 2026 standard Elements shipping rate event

With ordinary, Intent-based Express Checkout, `expressCheckoutElement.on('shippingratechange', handler)` receives the customer's newly selected `shippingRate`, including its ID, amount, display name and any delivery estimate. The event is unavailable for Elements with Checkout Sessions, where rate changes are managed through the [[source-stripe-js-custom-checkout-session-object#Display amounts, taxes and shipping|Checkout Session]]. The dated event reference describes updating the Session server-side after payment as the alternative to handling this callback. See raw lines 5–24 and 84–108.

Call `resolve(payload)` for a valid rate or `reject()` for an invalid rate. The resolve payload can carry supported line items, Apple Pay recurring or automatic-reload request options, and shipping rates. The first supplied rate is the default, and PayPal displays only the first ten. The April guide above shows an Elements amount update for its own Payment Intents example. See raw lines 23–85 for the November callback contract.

## Connect, environment, and disclosure

The Checkout Sessions Connect example creates the Session on the connected account with a `Stripe-Account` request header. The Payment Intents variant scopes the client Stripe instance with `stripeAccount` before creating the Element; its example specifies `apiVersion: '2026-03-25.dahlia'`. These are distinct path examples, not interchangeable secrets or a general version requirement. The guide also instructs registration of each domain where the Element appears. It describes HTTPS for development and production, wallet/browser conditions, and merchant responsibility to disclose Stripe's collection of interaction data and obtain needed rights and consents. Account-specific eligibility, final payment outcome, and current Connect behavior were not tested by this capture.

## Detail locators

- [[raw/stripe-express-checkout-element-accept-payment-2025|2026-04-21 combined guide]], Checkout Sessions path lines 28–472; Dashboard default and optional override 51–65; server Session/client secret 67–87; client confirmation 221–237; tests 378–439; Connect 441–466.
- Same guide, Payment Intents path lines 474–1892; path-specific ordering preference 478; Dashboard default and method table 499–519; Elements options 604–629; customer details and wallet events 673–995; ConfirmationToken option 1073–1219; server Intent and authoritative amount 1221–1323; deferred confirm order 1325–1439; sandbox/Klarna fixtures 1443–1864; Connect 1865–1886.

## Related Pages

- [[stripe-express-checkout-element]] — concept and integration context.
- [[source-stripe-express-checkout-element]] — Element overview and button behavior.
- [[source-stripe-express-checkout-element-migration]] — Payment Request Button migration.
- [[stripe]] — provider.

## Related raw API references

- [[raw/stripe-elements-express-checkout-element-accept-a-payment-2026-11-07|2026-11-07 base-URL variant index]] — links the Checkout Sessions API and Payment Intents API pages (lines 9–14); their bodies were not captured in this unit.

## Raw Sources

- [[raw/stripe-js-elements-object-express-checkout-element-shippingratechange-event-2026-12-29|December 29, 2026 · Shippingratechange event]]

- [[raw/stripe-js-elements-object-express-checkout-element-shippingaddresschange-event-2026-12-29|December 29, 2026 · Shippingaddresschange event]]

- [[raw/stripe-elements-express-checkout-element-accept-a-payment-2026-12-29|December 29, 2026 · Accept a payment with the Express Checkout Element]]

- [[raw/stripe-elements-express-checkout-element-accept-a-payment-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-js-elements-object-express-checkout-element-shippingaddresschange-event-2026-11-07|Standard Express Checkout shipping address event (2026-11-07)]]
- [[raw/stripe-js-elements-object-express-checkout-element-shippingratechange-event-2026-11-07|Standard Express Checkout shipping rate event (2026-11-07)]]
- [[raw/stripe-express-checkout-element-accept-payment-2025|Express Checkout Element combined guide, captured 2026-04-21]] — historical detailed evidence.
