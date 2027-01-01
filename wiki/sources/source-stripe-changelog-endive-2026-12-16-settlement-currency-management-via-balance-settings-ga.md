---
title: "Stripe — Adds settlement currency management to the Balance Settings API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payouts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/settlement-currency-management-via-balance-settings-ga"
raw_files:
  - "stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga-2026-12-29.md"
---

## December 29, 2026 · Adds settlement currency management to the Balance Settings API

Stripe’s December 16, 2026 `2026-12-16.endive` release documents how to view and update settlement currencies for your own account or your connected accounts through the Balance Settings API. Connect platforms can enable additional settlement currencies for a connected account without adding a bank account, but the account still needs a bank account to receive payouts.

- Update `payments.settlement_currencies` through Balance Settings. The response reports each currency’s status and the default currency in `payments.default_settlement_currency`. The release lists only `settlement_currencies` as an added update parameter.
- Check your API version in Workbench. Upgrade to the corresponding SDK version or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga-2026-12-29|Adds settlement currency management to the Balance Settings API, December 29]] · What’s new and Impact, lines 7–17. Changes, REST API and SDK field mappings, lines 19–75. Upgrade, REST API and language-specific versions, lines 77–165.

## Related

[[stripe]] · [[stripe-payouts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga-2026-12-29|December 29, 2026 · Adds settlement currency management to the Balance Settings API]]

