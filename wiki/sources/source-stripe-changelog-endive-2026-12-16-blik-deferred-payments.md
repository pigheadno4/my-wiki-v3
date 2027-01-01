---
title: "Stripe — Adds BLIK support for deferred payments in the Payment Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-blik]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/blik-deferred-payments"
raw_files:
  - "stripe-changelog-endive-2026-12-16-blik-deferred-payments-2026-12-29.md"
---

## December 29, 2026 · Adds BLIK support for deferred payments in the Payment Element

The `2026-12-16.endive` release explicitly adds BLIK support for Payment Element integrations that collect payment details before creating a `PaymentIntent`.

To finalize these BLIK payments on the server, use a `ConfirmationToken`. The legacy server-side integration using `stripe.createPaymentMethod` does not support BLIK.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-blik-deferred-payments-2026-12-29|Adds BLIK support for deferred payments in the Payment Element, December 29]] · What’s new, line 9, and Impact, line 13.

## Related

[[stripe]] · [[stripe-blik]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-blik-deferred-payments-2026-12-29|December 29, 2026 · Adds BLIK support for deferred payments in the Payment Element]]

