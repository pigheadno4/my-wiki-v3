---
title: "Stripe — Fulfill orders"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/fulfillment"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-fulfillment-2026-12-29.md"
---

## December 29, 2026 · Fulfill orders

Stripe recommends automating order fulfillment for Mobile Checkout Elements payments using server-side webhooks. Businesses with low payment volume or experimental projects can also fulfill orders manually using Dashboard information, payment notifications or reports.

- Subscribe to `checkout.session.completed` and, if you accept delayed payment methods, `checkout.session.async_payment_succeeded`. Both handlers call the fulfillment function with the Checkout Session ID.
- Retrieve the Session from the API, check `payment_status`, fulfill the purchased items when appropriate and record fulfillment for that Session. Prevent duplicate fulfillment even when calls arrive concurrently. The example skips `unpaid` Sessions and leaves duplicate protection, fulfillment and recordkeeping for you to implement.
- A delayed payment can still be processing when checkout completes. Optionally handle `checkout.session.async_payment_failed` to notify the customer or use Stripe Workflows to alert your team.
- The documented local forwarding command requires Stripe CLI v1.51.0 or later. Test checkout in the app, verify event forwarding and server logs, then register the server endpoint and test again.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-fulfillment-2026-12-29|Fulfill orders, December 29]] · Lines 7–22 cover manual and automatic fulfillment. Lines 24–65 cover the server function and its unfinished implementation steps. Lines 76–142 cover webhook handling, signature verification and delayed payment outcomes. Lines 144–146 cover team notifications. Lines 148–179 cover local testing and endpoint registration.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-fulfillment-2026-12-29|December 29, 2026 · Fulfill orders]]

