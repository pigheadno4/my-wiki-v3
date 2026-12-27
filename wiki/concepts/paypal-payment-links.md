---
title: "PayPal Payment Links and Buttons"
type: concept
category: technology
tags: [paypal, payment-links, buy-button, qr-code, no-code, invoicing]
---

## PayPal Payment Links and Buttons

PayPal's suite of no-code payment acceptance tools. Payment links and QR codes take buyers to PayPal-hosted checkout. The December 26 UI guides describe on-site completion with stacked buttons, but also describe a checkout button that redirects to PayPal for more payment methods. 200+ countries, 23+ currencies, PCI compliance handled by PayPal.

## Four Options

| Option | Use case |
| --- | --- |
| **Payment Link** | Shareable URL via email/social/messages; reusable |
| **Buy Button** | Single product HTML embed on a website |
| **Shopping Cart Button** | Multi-product cart with Add to Cart + View Cart buttons |
| **QR Code** | In-person / contactless payments |

The dashboard offers no-code creation. Embedding a Buy Button or Shopping Cart Button requires basic HTML editing.

## API Details

Endpoint: `POST /v1/checkout/payment-resources` — returns `PLB-*` ID; payment link URL is in `links[]` with `rel: "payment_link"`. PUT is full replace. DELETE is permanent. Must enable "Payment Links & Buttons" in app credentials.

The `paypal/postman-collections` baseline at `7f7240a` provides create, list, retrieve, replace, and delete payment-resource examples. This is runnable payload evidence only; current enablement and endpoint behavior remain governed by product documentation and the live API.

## Integration Options

> [!warning] December 26 API guides disagree about buttons
> The [[source-paypal-portal-api-payment-links-buttons|v1 API overview]] limits creation to links and says the response contains no button code. The [[source-paypal-portal-payment-links-buttons-stacked-buttons|stacked buttons guide]] describes `integration_mode=BUTTON` and HTML and React embed code in `code_snippets.stacked`. Confirm the supported mode for your integration. The [[source-paypal-portal-payment-links-buttons-cross-sells|cross-sells guide]] requires `LINK` mode on both sides.

- **UI Editor**: dashboard, no-code, manual management, low-to-medium volume
- **API** — Programmatic creation for dynamic or high-volume integrations. Link mode returns a URL. See the differing descriptions of button mode above.

### Native mobile hosted-browser pattern

The `paypal-examples/paypal-android-sdk-demo-app` baseline at `d1137d5` opens a pre-created sandbox Payment Link in an Android Custom Tab and handles both warm and cold App Link returns. This is a hosted checkout path, independent of the app's direct PayPal Android SDK order flow.

The independent iOS demo at `047a50e` opens a pre-created sandbox Payment Link with `UIApplication.shared.open`, registers an associated domain, and handles the Universal Link through SwiftUI `onOpenURL`. This is likewise separate from its direct PayPal iOS SDK flow.

> [!warning] Return links do not prove payment
> The Android sample marks its UI complete from an expected return host and a path containing `success`. The iOS sample is weaker: it checks only that the path equals `/success`, trusts the `amt` query parameter, and does not validate the host. Neither verifies the transaction first. Production apps must use trusted server-side payment state, APIs, PDT validation, or webhooks before fulfillment.

## Payment Methods

PayPal, Pay Later, Venmo, Apple Pay, debit/credit cards. Invoicing also adds Pay by Bank (ACH).

## Key Constraints

- **No expiration** — links never expire; no single-use support
- **One-time payments only** — no subscriptions
- **Venmo not testable in sandbox** — must test live
- **Shipping settings** — The December 26 FAQ excludes the bulk shipping override. The dashboard guide offers **Use shipping from my settings**, and the API use cases show explicit `PREFERENCE` and `PROFILE` selections for configured rates. See [[source-paypal-portal-payment-links-buttons-faq]], [[source-paypal-portal-payment-links-buttons-manage-inventory-variants-taxes]] and [[source-paypal-portal-payment-links-buttons-use-cases]].
- **Payment events** — The [[source-paypal-portal-payment-links-buttons-webhooks|December webhook guide]] excludes dashboard-created and pre-release resources. After a hold is released, PayPal sends no second payment-resource event announcing completion. Check capture details using the transaction ID. Subscribe separately to standard webhooks for refunds, reversals and disputes. Earlier integration guidance also covers PDT and IPN.

## Payment Links vs Invoicing

Key differences:

- **Payment Links**: reusable, anyone with the link, one-time only, customer can set amount, no partial payments, no ACH
- **Invoicing**: specific customer, one per transaction, partial payments, reminders/tracking, ACH supported

Both support: hosted payment page, discounts, taxes, PCI compliance, Dashboard or API integration.

## Key Players

- [[paypal]] — Payment Links and Buttons product owner
- See also [[stripe-payment-links]] — Stripe's equivalent product

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-payment-links-buttons-cross-sells]] - 2026-12-26 · Payment Links and Buttons v1 REST API guide to cross-sells for up to five active links from the same seller in the same currency, requiring LINK mode on both sides and warning that omitting cross_sells on PUT clears the set
- [[source-paypal-portal-payment-links-buttons-stacked-buttons]] - 2026-12-26 · PayPal Payment Links and Buttons v1 REST API guide to stacked buttons in `BUTTON` mode, HTML and React embeds, and label clearing on full replacement, with conflicting links-only guidance and no production availability established by the sandbox examples
- [[source-paypal-portal-payment-links-buttons-webhooks]] - 2026-12-26 · Payment Links and Buttons v1 webhook guide for sellers and partners, excluding dashboard-created and pre-release resources, with capture polling to confirm completion after a hold is released

### Earlier entries

- [[source-paypal-portal-api-payment-links-buttons]] - 2026-12-26 · Payment Links and Buttons v1 REST API guide for merchants with a Business account and enabled app credentials, covering reusable payment links only, no button code, full replacement and permanent deletion
- [[source-paypal-portal-payment-links-buttons-create-buy-button]] - 2026-12-26 · PayPal Business guide to embedding and testing single or stacked buy buttons, including when a currency code change requires replacing the embed code
- [[source-paypal-portal-payment-links-buttons-customize]] - 2026-12-26 · Payment Links and Buttons UI guide covering region-dependent second-button options, conflicting stacked checkout directions and auto-return for all cart transactions or each individual Payment Link or Buy Button
- [[source-paypal-portal-payment-links-buttons-faq]] - 2026-12-26 · Payment Links and Buttons FAQ covering one-time payments only for payment links, with no subscriptions, single-use links or expiration, Live-only Venmo testing and button code replacement after product currency changes
- [[source-paypal-portal-payment-links-buttons-manage-inventory-variants-taxes]] - 2026-12-26 · Payment Links and Buttons no-code dashboard guide for Business Account merchants covering inventory, checkout fees and taxes, and up to five variations per item with images and prices limited to the first variant’s options
- [[source-paypal-portal-payment-links-buttons-share-payment-link]] - 2026-12-26 · No-code guide to sharing and testing payment links and QR codes with a PayPal business account. QR codes do not expire, but deleting the link leads to Page not found. Payment methods depend on buyer country and eligibility
- [[source-paypal-portal-payment-links-buttons-troubleshooting]] - 2026-12-26 · Payment Links and Buttons troubleshooting for Business accounts, JavaScript SDK v5 loading once per currency per page and product-specific locale overrides affecting all buyers
- [[source-paypal-portal-payment-links-buttons-use-cases]] - 2026-12-26 · Payment Links and Buttons REST API v1 use cases for merchants with a business account and the app option enabled, covering payment links only, full replacement and permanent deletion, with no button code

- [[source-paypal-payment-links-overview]] — 4-option comparison, Payment Links vs Invoicing table
- [[source-paypal-invoicing-overview]] — Invoicing detailed docs
- [[source-github-postman-collections]] — exact-commit Payment Resources API request examples
- [[source-github-paypal-android-sdk-demo-app]] — Android Custom Tab and App Link reference flow with settlement-verification boundary
- [[source-github-paypal-ios-sdk-demo-app]] — iOS browser launch and Universal Link reference flow with stricter verification warnings
