---
title: "Stripe — Adds settlement currency management to Balance Settings"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payouts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/settlement-currency-management-balance-settings"
raw_files:
  - "stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings-2026-12-29.md"
---

## December 29, 2026 · Adds settlement currency management to Balance Settings

The October 28, 2026 `2026-10-28.preview` release documents how Connect platforms can enable or disable settlement currencies for connected accounts through Balance Settings without an external bank account for each currency. Users outside Connect platforms can manage settlement currencies for their own accounts through the same API.

- Update `payments.settlement_currencies` using ISO 4217 currency codes and the values `enabled` or `disabled`. The response can also report `restricted_by_application`.
- Read `payments.default_settlement_currency` from the response, where it is always present. The release lists only `settlement_currencies` as a new update parameter. The bank account exception concerns Connect settlement configuration and does not establish payout eligibility.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect where applicable. The language-specific upgrade instructions describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings-2026-12-29|Adds settlement currency management to Balance Settings, December 29]] · What’s new and Impact, lines 7–22. Changes, REST API and SDK mappings, lines 24–80. Upgrade, REST API and language-specific instructions, lines 82–170.

## Related

[[stripe]] · [[stripe-payouts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings-2026-12-29|December 29, 2026 · Adds settlement currency management to Balance Settings]]

