---
title: "Stripe — Build a Subscriptions Integration"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-12-29.md"
  - "stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-12-29.md"
  - "stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-11-07.md"
  - "stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-11-07.md"
  - "stripe-build-subscriptions-2026.md"
tags: [stripe, subscriptions, billing, checkout, elements, customer-portal, billing-mode, webhooks]
---

## December 29, 2026 · Build a subscriptions integration (React Native)

The December 29, 2026 React Native guide shows developers how to sell fixed-price subscriptions with the Mobile Payment Element. The server creates the Customer and Subscription, and PaymentSheet confirms the first invoice’s PaymentIntent and handles required authentication.

- Initialize `StripeProvider` or `initStripe` with a publishable key. The guide leaves the React Native SDK version unpinned and requires `pod install` for iOS. On iOS, developers generally must use Apple’s in-app purchase APIs for digital products or services consumed in the app. Exceptions include one-to-one personal services and apps based in specific regions.
- Create a Product and recurring Price for each tier. Product `tax_code` is required for Managed Payments and optional otherwise. Confirm whether the business collects sales tax, VAT or GST before omitting `automatic_tax[enabled]=true` from Subscription creation. Without active registration in the customer’s jurisdiction, Stripe calculates zero tax. The sample request omits the setting and its response shows automatic tax disabled.
- Send the Customer and Price IDs to the server. Use `payment_behavior=default_incomplete`, expand `latest_invoice.confirmation_secret` and return its `client_secret` with the Subscription ID, Customer ID and ephemeral key secret. Flexible billing requires API `2025-06-30.basil` or later. The ephemeral-key example separately pins `2025-06-30.basil`. With `payment_settings.save_default_payment_method=on_subscription`, successful payment saves the subscription default.
- Pass the client secret, Customer ID and ephemeral key secret to `initPaymentSheet`, then call `presentPaymentSheet`. For iOS redirects, register a custom scheme, set `returnURL` and forward initial and subsequent URLs to `handleURLCallback`. Universal Links are unsupported here. Without a return URL, methods requiring one remain hidden.
- Optional recurring Apple Pay requires a merchant ID, certificate, Xcode capability, business country code and `cartItems` containing a recurring summary item with the intended charge. The merchant-token request is optional. Order tracking covers iOS 16 or later.
- Verify webhook signatures. Store invoice status on `invoice.paid` and check Subscription status and Product for access. Monitor `customer.subscription.created`, `customer.subscription.updated` and `customer.subscription.deleted`. On `invoice.payment_failed`, notify the customer and request new card details. On deletion, revoke access and remove the stored Subscription ID. A populated `request.id` identifies your API cancellation, so skip work already completed. A null value indicates automatic cancellation under your settings. A canceled Subscription cannot reactivate. Collect updated billing details, update the customer’s default payment method and create a new Subscription on the existing Customer.
- Disclose Stripe’s collection of Elements interaction data and obtain the necessary rights and consents.

> [!warning] Contradiction
> The prose calls the waiting Subscription `inactive`, while the create instructions and response use `incomplete` (lines 374, 395 and 804). The sample labels error-free presentation as payment success and the provisioning section equates `active` with payment. Delayed methods can still fail after PaymentSheet completes. Verify payment success before fulfillment. The event table’s `past_due` description for payment failure should not be generalized to an initial payment awaiting confirmation (lines 882–907, 920, 1120–1121 and 1198–1206).

On November 7, 2026, the recurring Apple Pay prose specified `cardItems` while the React Native example used `cartItems`. On December 29, 2026, both specify `cartItems`. December also adds `merchantDisplayName` to the PaymentSheet example without establishing a new SDK requirement (November lines 967–973, 1117–1121 and 1142–1148, December lines 878–885, 1029–1033 and 1054–1060).

November’s Product and Subscription examples omitted tax setup. December adds conditional Product tax codes and a Stripe Tax step for businesses collecting sales tax, VAT or GST. The create example still omits automatic tax and shows it disabled in the response (November lines 255–271 and 463–496, December lines 152–172, 335–343 and 374–406).

Both captures instruct developers to verify webhook signatures. December removes November’s unsigned Ruby fallback, adds an event-action table explaining cancellation attribution and leaves business actions as placeholders. The illustrated local forwarding command adds `--all-snapshot` and requires Stripe CLI `v1.51.0` or later. The installation example changes from npm to a macOS or Linux script (November lines 209–225 and 1200–1282, December lines 107–122 and 1112–1194).

December switches the Accounts v2 invoice preview from `Stripe::Subscription.retrieve` and `Stripe::Invoice.create_preview` to `client.v1` calls. Both dates retain a mismatch. The preview app sends neither `customerAccountId` for `customer_account` nor `customerId` for `customer`. The separate plan update already sent the `newPriceId` its handler reads in November (November lines 1373–1427 and 1435–1521, December lines 1285–1339 and 1347–1433).

December replaces November’s object diagram and entitlement walkthrough with a native integration overview. For digital products or services consumed in the app, November said developers must use Apple’s in-app purchase APIs. December explicitly scopes the instruction to iOS and says developers generally must use those APIs, retaining the same example exceptions. These edits establish no new app eligibility or changed entitlement timing. First-invoice confirmation, the flexible billing version floor and delayed-payment precautions remain unchanged (November lines 24–150, 463–479 and 1008–1014, December lines 24–48, 374–390 and 920–926).

Evidence — [[raw/stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-12-29|Build a subscriptions integration (React Native), December 29]] · December 29, 2026 lines 21–48, 50–122, 124–172, 200–224, 254–256, 315–406, 678–682, 804–853, 856–998, 1000–1076, 1112–1206, 1208–1261, 1263–1283, 1285–1433, 1435–1482 and 1530–1534.

## December 29, 2026 · Build a subscriptions integration (iOS)

The December 29, 2026 iOS guide shows developers how to sell fixed-price subscriptions through native PaymentSheet. The server creates the Customer and Subscription, and the app confirms the first invoice’s PaymentIntent with the Mobile Payment Element, which handles required authentication.

- For digital products or services consumed in the app, Stripe says developers generally must use Apple’s in-app purchase APIs. Exceptions include one-to-one personal services and apps based in specific regions. The guide describes iOS 13 or later without pinning an SDK release. For native authentication redirects, configure a custom URL scheme and `returnURL`, then forward callbacks to `StripeAPI.handleURLCallback`. This route excludes Universal Links.
- Create a Product and recurring Price for each tier. Product `tax_code` is required for Managed Payments and optional otherwise. Confirm whether the business collects sales tax, VAT or GST before omitting `automatic_tax[enabled]=true` from Subscription creation. Stripe calculates zero tax without active registration in the customer’s jurisdiction. The sample create request omits this setting and its response shows tax disabled.
- Pass the Customer and Price IDs to the server. Use `payment_behavior=default_incomplete`, expand `latest_invoice.confirmation_secret` and return its `client_secret` with the Subscription ID, Customer ID and ephemeral key secret. Flexible billing requires API `2025-06-30.basil` or later. The ephemeral-key example separately pins `2025-06-30.basil`. With `payment_settings.save_default_payment_method=on_subscription`, successful payment saves the subscription default.
- Verify webhook signatures. Store the paid invoice status on `invoice.paid` and check Subscription status and Product for access. On `invoice.payment_failed`, notify the customer and request new card details. On `customer.subscription.deleted`, revoke access and remove the stored Subscription ID. A populated `request.id` identifies your API cancellation, so skip work already completed. A null value indicates automatic cancellation under your settings. A canceled Subscription cannot reactivate. Collect updated billing details, update the customer’s default payment method and create a new Subscription on the existing Customer.
- Disclose Stripe’s collection of Elements interaction data and obtain the necessary rights and consents.

> [!warning] Contradiction
> The guide calls the waiting Subscription `inactive`, while the create instructions and response use `incomplete` (lines 337, 358 and 767). The provisioning section equates `active` with payment, but delayed methods can still fail after PaymentSheet completes. Verify payment success before fulfillment. The event table’s `past_due` description for payment failure should not be generalized to an initial payment still awaiting confirmation (lines 337, 861, 1057–1058 and 1135–1143).

On November 7, 2026, the iOS plan update sent `priceId` while Ruby read `newPriceId`. On December 29, 2026, both use `newPriceId` (November lines 1309 and 1338, December lines 1222 and 1251). December also changes the Accounts v2 invoice preview to `client.v1` calls. Its handler still expects `customerAccountId` for `customer_account`, while the app sends `customerId` for the Customers v1 branch (November lines 1359–1425, December lines 1272–1338).

November’s Product and Subscription examples omitted tax setup. December adds conditional Product tax codes and a Stripe Tax step for businesses collecting sales tax, VAT or GST, while retaining the create example with automatic tax disabled (November lines 253–269 and 404–457, December lines 150–170, 305–313 and 345–368). Both guides require signature verification in prose. December removes November’s unsigned Ruby fallback, adds an event-action table and requires Stripe CLI `v1.51.0` or later for the illustrated `--all-snapshot` forwarding command. The handler still leaves business actions to the developer (November lines 1136–1217, December lines 1049–1129).

December replaces November’s object diagram and entitlement walkthrough with a native integration overview. Apple’s in-app purchase wording changes from “must” to “generally must” with the same example exceptions. The first-invoice flow, flexible billing version floor and delayed-payment warning remain unchanged. These edits establish no new app eligibility or service rollout (November lines 24–150, 426–443 and 948–954, December lines 24–48, 337–354 and 861–867).

Evidence — [[raw/stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-12-29|Build a subscriptions integration (iOS), December 29]] · December 29, 2026 lines 21–60, 84–119, 122–170, 252–368, 641–644, 767–811, 824–935, 937–1047, 1049–1143, 1145–1189, 1191–1211, 1213–1344 and 1433–1435.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Full step-by-step integration guide for subscriptions across three UI paths: Stripe-hosted Checkout, Embedded Checkout, and Custom Elements form. 10,049 lines; 10 CDN images not downloaded.

## Three Integration Paths

| Path | Key API |
| --- | --- |
| Stripe-hosted page | `checkout.sessions.create({ mode: 'subscription', line_items, success_url })` |
| Embedded page | `checkout.sessions.create({ ui_mode: 'embedded_page', return_url })` → `stripe.createEmbeddedCheckoutPage({ fetchClientSecret })` |
| Custom Elements | SetupIntent → PaymentElement → `stripe.preparePaymentMethod()` → `subscriptions.create()`. See [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] for the separately dated Elements variant based on Checkout Sessions. |

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-66e2b44856-2026-11-07]] — November embedded Checkout variant navigator.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents]] — Subscription integration variant using Elements with Payment Intents.

- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element]] — Subscription integration variant using Android Mobile Payment Element.

- [[source-stripe-build-subscriptions#November 2026 iOS Mobile Payment Element]] — Separate November fixed-price subscription guide for native iOS PaymentSheet.

- [[source-stripe-build-subscriptions#November 2026 React Native Mobile Payment Element]] — Separate November fixed-price subscription guide for React Native PaymentSheet.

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

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-12-29|December 29, 2026 · Build a subscriptions integration (React Native)]]

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-12-29|December 29, 2026 · Build a subscriptions integration (iOS)]]

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-ddefdc6c31-2026-11-07|November 2026 iOS Mobile Payment Element subscription guide (1,523 lines)]]
- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-bd83b80120-2026-11-07|November 2026 React Native Mobile Payment Element subscription guide (1,623 lines)]]
- [[stripe-build-subscriptions-2026]] — verbatim full integration guide (10,049 lines, 3 paths, 10 CDN images not downloaded)
