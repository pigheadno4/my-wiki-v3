---
title: "Stripe — Adds PaymentRecord support to Refunds"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-refunds]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview-2026-12-29.md"
---

## December 29, 2026 · Adds PaymentRecord support to Refunds

Stripe’s `2026-12-16.preview` changelog documents how accounts with Off-Session Payments API or Orchestration access can create and filter Refunds by Payment Record ID and reconcile payments without storing a separate PaymentIntent or Charge ID. The expandable `Refund.payment_record` property contains the refunded payment’s Payment Record ID or `null` if none exists.

- The preview version alone does not grant access. Without the required access, requests passing `payment_record` return `parameter_unknown` and Refund objects omit the property.
- For manually reported payments made outside Stripe, passing a Payment Record ID cannot create a refund. Report the refund on the Payment Record to record it.
- Upgrade to the corresponding preview SDK or, for direct REST requests without an SDK, set `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint API versions and test the integration, including Connect where applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview-2026-12-29|Adds PaymentRecord support to Refunds, December 29]] · What’s new, lines 9–15. Impact, line 19. Changes, lines 23–69. Upgrade, lines 71–159.

## Related

[[stripe]] · [[stripe-refunds]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview-2026-12-29|December 29, 2026 · Adds PaymentRecord support to Refunds]]

