---
title: "Stripe — Build an in-app checkout with Checkout Sessions"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-2026-12-29.md"
---

## December 29, 2026 · Build an in-app checkout with Checkout Sessions

Stripe’s private-preview Mobile Checkout Elements lets developers build native iOS and Android checkout layouts backed by Checkout Sessions. The app and Elements share checkout state, while Checkout Sessions manages line items, tax, shipping and totals.

- Request preview access by sharing your email address. The server creates a Checkout Session and returns its client secret to the app, which initializes the SDK, reads checkout data and places Elements in its layout.
- The preview requires a customer email and excludes subscription and setup-mode Sessions, Connect payments using `on_behalf_of`, server-side line-item updates, manual approval and other custom server-side checkout logic. It supports shipping address collection but excludes shipping option collection.
- Checkout Sessions models the full checkout. With Payment Intents and the mobile Payment Element, your integration calculates and stores order amounts and details. Some Payment Intents and Customer Sessions controls lack preview equivalents. Review requirements with your Stripe contact before migrating if you depend on low-level controls.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-2026-12-29|Build an in-app checkout with Checkout Sessions, December 29]] · December 29, 2026 capture, lines 12–16 for platform scope and access, 26–44 for capabilities, 46–53 for the server, app and customer flow, 55–73 for preview exclusions and migration advice, and 75–84 for the Payment Intents comparison.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-2026-12-29|December 29, 2026 · Build an in-app checkout with Checkout Sessions]]

