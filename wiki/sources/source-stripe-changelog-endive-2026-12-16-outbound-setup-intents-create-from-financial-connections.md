---
title: "Stripe — Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/outbound-setup-intents-create-from-financial-connections"
raw_files:
  - "stripe-changelog-endive-2026-12-16-outbound-setup-intents-create-from-financial-connections-2026-12-29.md"
---

## December 29, 2026 · Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts

Stripe’s `2026-12-16.preview` release documents creating an Outbound Setup Intent directly from a Financial Connections Account ID. Integrators who collect and verify bank account details through Financial Connections can reuse that ID when setting up payout methods without re-entering bank details.

- Call `/v2/money_management/outbound_setup_intents/create_from_financial_connections` with the account ID in `financial_connections_account`. Set `usage_intent` to `transfer` for transfer use. Omitting it defaults to `payment`.
- Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-outbound-setup-intents-create-from-financial-connections-2026-12-29|Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts, December 29]] · What’s new and Impact, lines 9–15. Changes, lines 19–65. Upgrade, lines 69–155.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-outbound-setup-intents-create-from-financial-connections-2026-12-29|December 29, 2026 · Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts]]

