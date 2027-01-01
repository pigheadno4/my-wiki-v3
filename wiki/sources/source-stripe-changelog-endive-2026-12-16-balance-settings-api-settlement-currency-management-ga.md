---
title: "Stripe — Makes settlement currency management generally available in the Balance Settings API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payouts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/balance-settings-api-settlement-currency-management-ga"
raw_files:
  - "stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga-2026-12-29.md"
---

## December 29, 2026 · Makes settlement currency management generally available in the Balance Settings API

Stripe’s December 16, 2026 changelog announces general availability of settlement currency management through the `Balance Settings API` for your own account or connected accounts. In `2026-12-16.preview`, responses always include `payments.default_settlement_currency` and `payments.settlement_currencies`, both previously optional.

Connect platforms can enable additional settlement currencies for connected accounts without adding a bank account. Payouts still require a bank account.

The response change adds no request requirements and requires no integration changes. Stripe lists field changes for REST, Ruby, Python, PHP and Node.js, with Java, Go and .NET unaffected. To adopt `2026-12-16.preview`, SDK users upgrade to the corresponding SDK version. Callers who do not use an SDK include `Stripe-Version: 2026-12-16.preview` in API requests. Update webhook endpoint versions and test the integration, including Connect where applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga-2026-12-29|Makes settlement currency management generally available in the Balance Settings API, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–59. Upgrade, lines 61–149.

## Related

[[stripe]] · [[stripe-payouts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga-2026-12-29|December 29, 2026 · Makes settlement currency management generally available in the Balance Settings API]]

