---
title: "Stripe — Adds Tron as a supported network for stablecoin payments"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-stablecoin-payments]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/adds-tron-as-a-supported-network-for-stablecoin-payments"
raw_files:
  - "stripe-changelog-endive-2026-11-18-adds-tron-as-a-supported-network-for-stablecoin-payments-2026-12-29.md"
---

## December 29, 2026 · Adds Tron as a supported network for stablecoin payments

Stripe’s `2026-11-18.endive` release adds Tron for USDT stablecoin payments. After a successful payment over Tron, `Charge.payment_method_details.crypto.network` reports `tron`.

- Update code that checks specific crypto network values to handle `tron`. The REST API adds it to `payment_method_details.crypto.network` on `Charge`, `PaymentAttemptRecord` and `PaymentRecord`.
- The changelog lists enum additions for Python, PHP, Node.js and Go. It marks Ruby, Java and .NET SDKs unaffected by this change.
- To upgrade, check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK upgrade instructions allow 72 hours to roll back the Workbench version upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-adds-tron-as-a-supported-network-for-stablecoin-payments-2026-12-29|Adds Tron as a supported network for stablecoin payments, December 29]] · What’s new and Impact, lines 7–13. Changes, REST API and SDK tables or exceptions, lines 15–57. Upgrade, REST API and language-specific steps, lines 59–147.

## Related

[[stripe]] · [[stripe-stablecoin-payments]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-adds-tron-as-a-supported-network-for-stablecoin-payments-2026-12-29|December 29, 2026 · Adds Tron as a supported network for stablecoin payments]]

