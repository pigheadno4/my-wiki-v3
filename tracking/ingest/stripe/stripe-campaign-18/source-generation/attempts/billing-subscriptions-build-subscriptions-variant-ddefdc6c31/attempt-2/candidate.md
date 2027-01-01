---
title: "Stripe — Build a Subscriptions Integration"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-11-07.md"
  - "stripe-build-subscriptions-2026.md"
tags: [stripe, subscriptions, billing, checkout, elements, customer-portal, billing-mode, webhooks]
---

## Summary

Full step-by-step integration guide for subscriptions across three UI paths: Stripe-hosted Checkout, Embedded Checkout, and Custom Elements form. 10,049 lines; 10 CDN images not downloaded.

## Three Integration Paths

| Path | Key API |
| --- | --- |
| Stripe-hosted page | `checkout.sessions.create({ mode: 'subscription', line_items, success_url })` |
| Embedded page | `checkout.sessions.create({ ui_mode: 'embedded_page', return_url })` → `stripe.createEmbeddedCheckoutPage({ fetchClientSecret })` |
| Custom Elements | SetupIntent → PaymentElement → `stripe.preparePaymentMethod()` → `subscriptions.create()` |

## Key Implementation Notes

**`billing_mode: { type: 'flexible' }`** in `subscription_data`: more predictable subscription behavior; requires Stripe API version `2025-06-30.basil`.

**Provision access**: listen to `customer.subscription.created/updated/deleted`; check `subscription.status`; store `product.id` + `subscription.id` + `customer.id` in DB. Use entitlements to gate features.

**Minimum webhook events**:
- `checkout.session.completed` — new subscription created
- `invoice.paid` — recurring payment succeeded
- `invoice.payment_failed` — payment failed; notify customer

**Customer portal**: `stripe.billingPortal.sessions.create({ customer_account: acct_xxx })` (v2) OR `{ customer: cus_xxx }` (v1); pass `return_url`.

**Test payment methods**: BECS (900123456 / BSB 000000), Credit cards (4242/3155/9995), SEPA (AT321904300235473204).

## November 2026 iOS Mobile Payment Element

The [November 7, 2026 iOS capture](https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=mobile&platform=ios) covers fixed-price recurring purchases with native StripePaymentSheet. Its Basic and Premium setup uses monthly Prices on separate Products. The registration and creation examples use a Customers API `Customer` and pass its ID and the chosen Price to the server. The guide describes customer-configured Accounts separately in the resource definitions and preview examples (raw lines 21–48, 123–150, 225–245 and 351–443).

### Create and confirm the first invoice payment

The backend uses `payment_behavior=default_incomplete` and expands `latest_invoice.confirmation_secret`. It returns `subscription.latest_invoice.confirmation_secret.client_secret` so PaymentSheet can confirm the first invoice’s PaymentIntent and handle SCA when required. The request enables `payment_settings.save_default_payment_method=on_subscription` to save the default on successful payment. The prose calls the awaiting-payment Subscription “inactive,” but the create instructions and illustrated response use `incomplete`. The capture requires `2025-06-30.basil` or later for `billing_mode[type]=flexible`, and separately pins the Customer ephemeral-key example to `2025-06-30.basil`. The app passes the Customer ID and ephemeral key in `PaymentSheet.Configuration.customer` (raw lines 426–447, 730–733, 805–810, 856 and 864–954).

For redirect authentication, configure the app’s custom URL scheme and PaymentSheet `returnURL`, then forward the callback to `StripeAPI.handleURLCallback`. The November guide excludes Universal Links for this native return route. See [[source-stripe-inapp-digital-goods-checkout#Universal Links setup]] for the distinct app-to-web return. The guide says the iOS SDK supports iOS 13 and above, yet its instructions point to the latest version without pinning a release. Check the deployment target against the selected release in [[stripe-ios-sdk#Platform and migration history]] (raw lines 152–186 and 956–1022).

Optional recurring Apple Pay has its own merchant ID, certificate, capability, and payment-request summary requirements. The sample gates the recurring summary item on iOS 15 and the recurring payment request on iOS 16. The guide also describes iOS 16 order tracking separately. The November 7 guide says to use Apple’s in-app purchase APIs for digital goods or services consumed within the app. It gives one-to-one personal services and apps based in specific regions as examples of exceptions, and links to Apple’s App Store Review Guidelines. The captured example establishes no particular app, storefront or SDK-release eligibility (raw lines 21–27 and 1024–1134).

### Payment completion and access

`allowsDelayedPaymentMethods` permits methods for which `PaymentSheet` can report completion before final payment success or failure. Fulfill after verified payment success. The guide tells handlers to verify webhook signatures and to use the Subscription’s status and subscribed Product to decide access. Its Ruby fixture includes a conditional unsigned branch, even though the guide calls for verification. Review [[source-stripe-subscriptions-webhooks#Key takeaways]] for the event routes. A completed sheet or an `active` Subscription alone does not prove invoice settlement. For feature-based access, retrieve verified active Entitlements or use the verified Active Entitlement Summary event. The guide’s creation example does not resolve when access can be granted. See [[stripe-subscriptions#Extensions]] for the dated entitlement-timing distinction (raw lines 123–150, 946–954 and 1136–1230).

### Cancellation and plan changes

The demonstrated cancellation is immediate. After `customer.subscription.deleted`, update the stored subscription record and limit access. The guide says a canceled Subscription cannot reactivate. It calls for updated billing details and a new Subscription with the existing customer record. See [[source-stripe-subscriptions-cancel#Cancellation events and historical qualifications]] (raw lines 1232–1276).

The optional plan change updates the item on the existing Subscription and emits `customer.subscription.updated`. Its app passes `priceId`, whereas the handler reads `newPriceId`. The separate preview replaces the current item in a proposed state for a proration estimate without changing the Subscription. The app sends `customerId`; the Accounts v2 example expects `customerAccountId` and uses `customer_account`, while the Customers v1 example uses `customer`. These are separate fixture shapes. See [[source-stripe-api-invoices-create-preview#Tax identity and proration]] (raw lines 1300–1431).

## Related Pages

- [[stripe-subscriptions]] — concept page (updated with billing_mode, provision access pattern)
- [[source-stripe-checkout-subscriptions-quickstart]] — simpler Checkout quickstart

## Raw Sources

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-11-07|November 2026 iOS Mobile Payment Element subscription guide (1,523 lines)]]
- [[stripe-build-subscriptions-2026]] — verbatim full integration guide (10,049 lines, 3 paths, 10 CDN images not downloaded)
