---
title: "Stripe — Adds the Financial Addresses v2 API for receiving funds in your financial accounts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds the Financial Addresses v2 API for receiving funds in your financial accounts

Stripe’s `2026-10-28.endive` release note adds `Financial Addresses v2` so integrations can create, retrieve and list financial addresses for receiving funds in financial accounts. Each address groups `bank_account` credentials by type under `aba`, `iban` or `sort_code`.

- `v2.money_management.financial_address.activated` and `v2.money_management.financial_address.failed` report address activation and failure. Activation alone does not confirm receipt of funds. The REST API also adds `financial_account_not_open`.
- Check the current API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific SDK instructions call for the latest SDK and a Workbench upgrade after testing. They specify a 72-hour rollback window for the API version.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-2026-12-29|Adds the Financial Addresses v2 API for receiving funds in your financial accounts, December 29]] · What’s new, lines 9–20. Impact, line 24. Changes, REST API and SDK tables, lines 28–170. Upgrade, REST API, lines 174–181, and language-specific instructions, lines 185–258.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-2026-12-29|December 29, 2026 · Adds the Financial Addresses v2 API for receiving funds in your financial accounts]]

