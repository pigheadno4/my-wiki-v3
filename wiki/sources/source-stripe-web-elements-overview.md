---
title: "Stripe Web Elements Overview"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: notes
canonical_url: "https://docs.stripe.com/payments/elements"
raw_files:
  - "stripe-payments-elements-2026-12-29.md"
  - "stripe-payments-elements-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-client-secret-reuse-2026-11-07.md"
  - "stripe-web-elements-overview-2025.md"
tags: [stripe, elements, payment-element, express-checkout, link, address-element, adaptive-pricing, checkout-sessions, payment-intents]
---

## December 29, 2026 · Stripe Elements

Developers can build a custom web checkout with prebuilt Stripe Elements. Stripe recommends `Checkout Sessions` with the Payment Element for most integrations and directs those developers to the Elements quickstart and Stripe Checkout guides.

- Use `Payment Intents` when you need to supply the final amount and build the surrounding checkout logic yourself. The overview’s feature guides cover this integration. Adaptive Pricing and the Currency Selector Element require `Checkout Sessions`.
- With `ui_mode: "elements"`, the Checkout Session client secret initializes Checkout. React uses `CheckoutElementsProvider` and `checkout.confirm()`. The HTML example creates and mounts the Payment Element, awaits `checkout.loadActions()` and calls `actions.confirm()`.

On November 7, 2026, the feature list lacked an API-specific routing note and the HTML example called `createPaymentElement()` twice (L9, L19–31). On December 29, 2026, Stripe identifies the feature guides as covering `Payment Intents`, redirects `Checkout Sessions` readers to the quickstart and Checkout guides, and shows one creation call (L9, L19–33). The API recommendation and client confirmation paths stayed the same (November L9, L53–55 and December L9, L55–57).

Evidence — [[raw/stripe-payments-elements-2026-12-29|Stripe Elements, December 29]] · L9 for client initialization and confirmation, L19–31 for feature guide selection, Get started L37–51 for component choices and Compatible APIs L55–67 for checkout responsibilities.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/elements

The November 7, 2026 web Elements guide recommends Checkout Sessions with the Payment Element for most integrations and describes separate React and HTML paths for initializing Checkout and confirming payment on the client.

- With `ui_mode: "elements"`, the Checkout Session client secret initializes Checkout. The React example imports from `@stripe/react-stripe-js/checkout`, passes the secret to `CheckoutElementsProvider` and calls `checkout.confirm()`. (L9)
- The HTML example passes a client secret promise to `stripe.initCheckoutElementsSdk()`, creates and mounts the Payment Element, then awaits `checkout.loadActions()` and calls `actions.confirm()` on the returned actions. (L9)
- The API comparison concerns the Payment Element. Checkout Sessions supports basic payments with `price_data` and fuller checkout flows. With Payment Intents, the developer supplies the final amount and builds the surrounding checkout logic, including taxes, discounts, shipping, subscriptions and currency conversion. (L53–65)
- Adaptive Pricing is available only with Checkout Sessions. The guide restricts the Currency Selector Element to that API for local-currency payments. (L9, L47)

> [!warning] Contradiction
> The earlier summary describes seven Elements as the complete set. The November guide explicitly points to additional Elements in the Stripe.js reference. The April 21, 2026 overview lists Link Authentication Element where the November guide lists Contact Details Element for Link autofill. The change in labels does not establish a rename, replacement or removal. (April overview, Available Elements, and November L35–49)

- [[stripe]]

## Summary

Overview of Stripe Elements — the prebuilt UI component library built on Stripe.js. Documents all 7 elements, their compatible APIs, and the key architectural difference between Checkout Sessions API (manages customer/shipping/tax/discounts/payment) and Payment Intents API (payment step only).

## Key Takeaways

- **Stripe Elements** = prebuilt UI components in Stripe.js; tokenizes payment details client-side, never touches your server
- **7 Elements** — see table below
- **Two compatible APIs**: Checkout Sessions (recommended) vs Payment Intents (lower-level)
- **Checkout Sessions API manages 5 concerns**: Customer, Shipping, Taxes, Discounts/coupons, Payment
- **Payment Intents API manages 1 concern**: Payment only — you build everything else
- **Adaptive Pricing**: only available with Checkout Sessions API
- **Currency Selector Element**: only compatible with Checkout Sessions API

### September 2025 Clover Stripe.js Intent state validation

On API version `2025-09-30.clover` and later, Stripe.js validates the state of the [[source-stripe-api-payment-intents-object#State and diagnostics|PaymentIntent]] or [[source-stripe-api-setup-intents-object#Client secret and diagnostics|SetupIntent]] when its client secret is reused to initialize Elements. The release lists `succeeded`, `canceled`, `processing`, `requires_capture`, and `requires_action` alongside a qualification for non-detachable methods such as Boleto, `knet`, OXXO, and `us_cash_voucher`. Its prose leaves the full state-by-method rule unspecified. It explicitly describes an initialization error for completed or processing Intents, where earlier versions could render a form whose payment attempt would fail.

Stripe directs integrations to handle initialization validation errors and initialize with a fresh Intent’s client secret after a rejection. For a new flow, use a fresh secret or verify the Intent is in a valid state, typically `requires_payment_method` or `requires_confirmation`. The note gives no exact error payload or rule for Checkout Session client secrets.

## 7 Elements

| Element | Purpose | API compatibility |
| --- | --- | --- |
| Payment Element | Accept 100+ payment methods including cards | Both |
| Express Checkout Element | Apple Pay, Google Pay, PayPal one-click buttons | Both |
| Link Authentication Element | Auto-fill saved payment/shipping via Link | Both |
| Address Element | Collect billing/shipping + display Link saved addresses | Both |
| Payment Method Messaging Element | Show Buy now, Pay later plans | Both |
| Currency Selector Element | Local currency choice with Adaptive Pricing | Checkout Sessions only |
| Tax ID Element | Collect business tax IDs for invoices/VAT | Both |

## API Comparison (from diagram)

| Checkout concern | Checkout Sessions API | Payment Intents API |
| --- | --- | --- |
| Customer management | ✓ Built-in | Build yourself |
| Shipping | ✓ Built-in | Build yourself |
| Taxes | ✓ Built-in | Build yourself |
| Discounts and coupons | ✓ Built-in | Build yourself |
| Payment | ✓ Built-in | ✓ Core feature |
| Adaptive Pricing | ✓ Only here | ✗ Not available |

## Features of Elements

- 100+ global payment methods including Apple Pay
- Link: auto-fill saved payment/shipping for returning customers
- Saved payment methods: built-in save/reuse/manage
- Compliance: globally compliant; mandates and consent notices handled automatically
- Up-to-date forms: localized, built-in error handling, provider requirements maintained by Stripe
- Appearance API: full CSS-level customization to match your site
- Address collection: full or partial billing addresses
- Other: CVC recollection, card brand control

- [[raw/stripe-js-appendix-custom-font-source-object-2026-11-07]] — November 2026 raw reference — The CustomFontSource object.

- [[raw/stripe-js-appendix-supported-locales-2026-11-07]] — November 2026 raw reference — Supported locales.

- [[raw/stripe-js-custom-checkout-change-appearance-2026-11-07]] — November 2026 raw reference — Change the visual customization of Elements using the Appearance API.

- [[raw/stripe-js-element-the-element-container-2026-11-07]] — November 2026 raw reference — Style the Element container.

## Related Pages

- [[stripe-elements]] — Stripe Elements concept page
- [[stripe-checkout]] — Checkout Sessions + Elements integration
- [[stripe-payment-intents]] — Payment Intents + Elements integration

- [[raw/stripe-js-appendix-supported-browsers-2026-11-07]] — November 2026 raw reference — Supported browsers.

## Raw Sources

- [[raw/stripe-payments-elements-2026-12-29|December 29, 2026 · Stripe Elements]]

- [[raw/stripe-payments-elements-2026-11-07|payments/elements · 2026-11-07]]

- [[raw/stripe-changelog-clover-2025-09-30-client-secret-reuse-2026-11-07|September 30, 2025 Clover Stripe.js Intent state validation changelog]]
- [[stripe-web-elements-overview-2025]] — Elements overview: 7 elements, 2 compatible APIs, API comparison diagram (Checkout Sessions vs Payment Intents), features list
