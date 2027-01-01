---
title: "Stripe — Build a Subscriptions Integration"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-11-07.md"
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

## November 2026 React Native Mobile Payment Element

The [November 7, 2026 React Native capture](https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=mobile&platform=react-native) uses Mobile Payment Element in a React Native app. It creates a Product and a recurring Price for each fixed-price tier and uses a Customers API `Customer` to associate payment methods. The guide mentions customer-configured Accounts in its resource definitions and shows a separate Accounts v2 preview branch. The actual subscription create request uses `customer` (raw lines 21–48, 123–150, 227–247 and 353–480).

The guide initializes Stripe with `StripeProvider` or `initStripe` and a publishable key. Its React Native package installation is unpinned, with a separate iOS native dependency installation step. Use [[stripe-react-native-sdk#Platform requirements]] for the selected version’s platform scope. The November guide calls for Apple’s in-app purchase APIs for digital goods or services consumed in-app, with examples of exceptions for one-to-one personal services and apps based in specific regions. It points to the App Store guidelines. See [[source-stripe-inapp-digital-goods-checkout#Universal Links setup]] for the separate app-to-web route (raw lines 27 and 152–205).

### First invoice and PaymentSheet

The app sends the selected Price and Customer IDs. The server creates with `payment_behavior=default_incomplete`, expands `latest_invoice.confirmation_secret`, and supplies its `client_secret` for first-payment confirmation. The narrative labels the awaiting-payment Subscription “inactive,” while the create instructions and response use `incomplete`. Flexible billing requires `2025-06-30.basil` or later. The Subscription request sets `payment_settings.save_default_payment_method=on_subscription` to save the method after payment success (raw lines 434–484 and 893).

The server’s ephemeral-key example separately pins `2025-06-30.basil`. It returns Subscription ID, first-invoice client secret, ephemeral key secret and Customer ID. The app uses `paymentIntentClientSecret`, `customerId` and `customerEphemeralKeySecret` with `initPaymentSheet`, then calls `presentPaymentSheet` to collect and confirm the first PaymentIntent. The Mobile Payment Element handles required SCA. For iOS redirect methods, register a custom scheme, pass `returnURL` to `initPaymentSheet`, and forward initial and subsequent URLs to the SDK’s `handleURLCallback`. The guide excludes Universal Links from this native return flow and says payment methods that require a return URL are hidden when it is missing (raw lines 901–1086).

Optional recurring Apple Pay sets `merchantCountryCode` to the business country and includes a recurring summary item. The prose calls the array `cardItems`, while the adjacent example uses `cartItems`. The recurring merchant-token request is optional. The separate Apple Pay order-tracking callback is scoped to iOS 16 or later (raw lines 1088–1198).

### Verified payment and access

The sample’s no-error presentation branch is labeled “Payment succeeded,” while the guide warns that `allowsDelayedPaymentMethods` lets the sheet complete before payment succeeds or fails. Fulfill only after verified final success. The guide calls for signature-verified webhooks, while its Ruby fixture contains a conditional unsigned branch. Use verified events for invoice payment and failure and for Subscription lifecycle changes. The guide checks Subscription status together with the subscribed Product for access and stores their IDs, the Customer ID, and status. A completed sheet or an `active` Subscription alone is insufficient evidence of invoice payment. For feature access, retrieve verified active Entitlements or use the verified Active Entitlement Summary event. The creation example does not resolve entitlement timing. See [[source-stripe-subscriptions-webhooks#Key takeaways]] and [[stripe-subscriptions#Extensions]] (raw lines 123–150, 985–1008 and 1200–1294).

### Cancellation and plan changes

The immediate cancellation example uses the deletion event to update the stored record and limit access. The guide says a canceled Subscription cannot reactivate and calls for a new subscription on the existing Customer record after updating billing details. The optional plan change updates the item and emits `customer.subscription.updated`. The separate invoice preview estimates proration using a proposed replacement item. Its app sends `priceId` and `newPriceId` with the Subscription ID but sends neither customer identity expected by the server examples. The Accounts v2 branch reads `customerAccountId` as `customer_account`, while the Customers v1 branch reads `customerId` as `customer`. See [[source-stripe-subscriptions-cancel#Cancellation events and historical qualifications]] and [[source-stripe-api-invoices-create-preview#Tax identity and proration]] (raw lines 1296–1349 and 1373–1521).

## Related Pages

- [[stripe-subscriptions]] — concept page (updated with billing_mode, provision access pattern)
- [[source-stripe-checkout-subscriptions-quickstart]] — simpler Checkout quickstart

## Raw Sources

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-11-07|November 2026 React Native Mobile Payment Element subscription guide (1,623 lines)]]
- [[stripe-build-subscriptions-2026]] — verbatim full integration guide (10,049 lines, 3 paths, 10 CDN images not downloaded)
