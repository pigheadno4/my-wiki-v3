---
title: "Stripe — Adds money management APIs for Global Payouts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments"
raw_files:
  - "stripe-changelog-endive-2026-10-28-v2-financial-accounts-transactions-adjustments-2026-12-29.md"
---

## December 29, 2026 · Adds money management APIs for Global Payouts

Stripe’s `2026-10-28.endive` release documents four Money Management API v2 resources for Global Payouts. Integrations can list and retrieve Financial Accounts, Transactions, Transaction Entries and Adjustments, with updates documented for Financial Accounts and Transactions.

- Financial Accounts expose available, inbound pending and outbound pending balances. Transaction updates cover `description` and `metadata`. Transaction Entries provide granular records, and Adjustments record changes Stripe makes to financial accounts.
- Handle the Transaction flow type rename from `fee_transaction` to `fee_batch`. Replace flat creation-time parameters with a nested `created` object on List requests for Transactions, Transaction Entries and Adjustments.
- Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific SDK instructions document a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-v2-financial-accounts-transactions-adjustments-2026-12-29|Adds money management APIs for Global Payouts, December 29]] · What’s new, lines 9–14. Impact, lines 18–21. Changes, REST API endpoints and events, lines 25–40, and SDK tables, lines 42–160. Upgrade, REST API and language-specific instructions, lines 162–248.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-v2-financial-accounts-transactions-adjustments-2026-12-29|December 29, 2026 · Adds money management APIs for Global Payouts]]

