---
title: "Stripe: Build a Payments Page"
type: source
date_ingested: 2026-04-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout"
raw_files:
  - "stripe-payments-checkout-2026-11-07.md"
  - "stripe-build-payments-page-2025.md"
tags: [stripe, checkout, checkout-sessions, payment-element, checkout-elements, adaptive-pricing]
date_updated: 2026-12-20
---

## November 2026 · payments/checkout

The November 7, 2026 website overview describes one-time and subscription payments across more than 125 local payment methods. It compares three Checkout Sessions UIs and recommends Full page, which merchants can embed or offer through a Stripe-hosted redirect. Embedded form and Elements provide progressively more customization with greater complexity and maintenance.

- **Full page** — Customers enter payment details on an embedded page or a Stripe-hosted page reached by redirect. Stripe rates complexity and ongoing maintenance as low. The UI offers 15 brand settings and a full order summary covering subtotals, tax, shipping, cross-sells, upsells, free trials, discounts and promo codes. (Stripe Checkout, L18 and L26–34)
- **Embedded form** — Customers enter payment details on the merchant’s site without redirection. The form offers 70 Appearance API settings and a limited order summary with subtotals, tax, shipping, discounts and promo codes. Stripe rates both complexity and maintenance as some. (Stripe Checkout, L21 and L26–34)
- **Elements** — Merchants build an embedded payment page with full CSS customization through the Appearance API. The UI has no built-in order summary and carries the highest stated complexity and maintenance. (Stripe Checkout, L24 and L26–34)
- **Built-in UI features** — All three list Adaptive Pricing, Link and dynamic payment methods. Full page and Embedded form also list Billing, Tax, Stripe Managed Payments and Surcharging. Only Full page lists Split-tender. These are distinctions in the documented built-in UI support. (Stripe Checkout, L26–29)
- **Integration management** — Stripe directs merchants to Checkout studio to build and manage these integrations. (Stripe Checkout, L15)

> [!warning] Contradiction · Historical comparison
> The earlier two-option comparison omits Embedded form as a distinct UI and describes Checkout Page as requiring no ongoing maintenance. The November 7, 2026 comparison lists three UIs and rates Full page maintenance as low. An embedded Full page and the separate Embedded form are distinct choices.

## Summary

Overview of Stripe's two Checkout UI options built on the Checkout Sessions API: Checkout Page (recommended, low complexity, full feature set) vs Checkout Elements (highest complexity, full CSS control, no order summary).

## Key Takeaways

- **Both UIs use the Checkout Sessions API** — same underlying API, different front-end experience
- **Checkout Page** (recommended): Billing, Tax, Adaptive Pricing, Stripe Managed Payments, Link, Dynamic payment methods, Surcharging, Split-tender; full order summary; hosted or embedded; low complexity; 15 brand settings; no ongoing maintenance
- **Checkout Elements**: Adaptive Pricing, Link, Dynamic payment methods only; no order summary; embedded only; highest complexity; full CSS via Appearance API; requires ongoing maintenance
- **100+ local payment methods** supported

## Checkout Page vs Elements

| | PAGE (Recommended) | ELEMENTS |
| --- | --- | --- |
| Hosting | Hosted or Embedded | Embedded only |
| Complexity | Low | Highest |
| Customization | 15 brand settings | Full CSS (Appearance API) |
| Order summary | Full (subtotals, tax, shipping, cross-sells, upsells, trials, discounts) | None |
| Ongoing maintenance | No | Yes |
| Extra features | Billing, Tax, Surcharging, Split-tender, Stripe Managed Payments | — |

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page
- [[stripe-payment-links]] — no-code peer product
- [[source-stripe-checkout-sessions]] — Checkout Sessions API deep dive
- [[source-stripe-accept-a-payment]] — full integration guide

## Related

- [[stripe]]

## Raw Sources
- [[raw/stripe-payments-checkout-2026-11-07|payments/checkout · 2026-11-07]]

- [[stripe-build-payments-page-2025]] — Checkout Page vs Elements comparison: feature matrix, hosting modes, maintenance tradeoffs, customization options, 3 PNG illustrations
