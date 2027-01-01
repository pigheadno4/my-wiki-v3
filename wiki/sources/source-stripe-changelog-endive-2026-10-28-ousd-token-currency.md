---
title: "Stripe — Adds Open USD (OUSD) as a supported token currency for crypto payments"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-stablecoin-payments]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/ousd-token-currency"
raw_files:
  - "stripe-changelog-endive-2026-10-28-ousd-token-currency-2026-12-29.md"
---

## December 29, 2026 · Adds Open USD (OUSD) as a supported token currency for crypto payments

Stripe’s `2026-10-28.endive` release adds `ousd` to `payment_method_details.crypto.token_currency` on `Charge`, `PaymentAttemptRecord` and `PaymentRecord`. Integrations can use this value to identify crypto payments that used Open USD.

The release lists enum additions for Python, PHP, Node.js and Go. It reports no effect on the Ruby, Java or .NET SDKs.

Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive` on API requests. Upgrade webhook endpoint API versions and test the integration, including Connect if used. The language-specific guides direct readers to complete the upgrade in Workbench and give a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-ousd-token-currency-2026-12-29|Adds Open USD (OUSD) as a supported token currency for crypto payments, December 29]] · What’s new and Impact, lines 7–13. Changes, lines 15–57. Upgrade, REST API and language-specific instructions, lines 59–147.

## Related

[[stripe]] · [[stripe-stablecoin-payments]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-ousd-token-currency-2026-12-29|December 29, 2026 · Adds Open USD (OUSD) as a supported token currency for crypto payments]]

