---
title: "Stripe — Adds ACH debit controls through Spending Mandates and Financial Account flow settings"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/ach-debit-controls-spending-mandates-financial-account-flow-settings"
raw_files:
  - "stripe-changelog-endive-2026-12-16-ach-debit-controls-spending-mandates-financial-account-flow-settings-2026-12-29.md"
---

## December 29, 2026 · Adds ACH debit controls through Spending Mandates and Financial Account flow settings

Stripe’s `2026-12-16.preview` release documents how to enable or disable external ACH debits, require matching active Spending Mandates and limit individual debits on Treasury Financial Accounts of type `storage`. These controls exclude microdeposit ACH debits of 1 USD or less.

- Update `flow_settings.received_debits.ach` on the Financial Account. Without configuration, ACH debits remain enabled and require no mandate.
- Before setting `flow_settings.received_debits.ach.mandate_behavior` to `required`, create a mandate for each expected vendor using the originator’s ACH Company ID and the financial address it debits. A mandate’s transaction limit overrides the account limit.
- For blocked Received Debits, inspect `status_details.failed.reason` for `debits_disabled`, `no_mandate` or `transaction_limit_exceeded`. Use `bank_transfer.spending_mandate` to identify the mandate or filter the list by `spending_mandate`. Use the debit test helper for sandbox simulations.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions specify a Workbench upgrade with a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-ach-debit-controls-spending-mandates-financial-account-flow-settings-2026-12-29|Adds ACH debit controls through Spending Mandates and Financial Account flow settings, December 29]] · What’s new, lines 9–23. Impact, lines 27–31. Changes, lines 35–213. Upgrade, REST API lines 217–226 and SDK versions and rollback instructions lines 228–303.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-ach-debit-controls-spending-mandates-financial-account-flow-settings-2026-12-29|December 29, 2026 · Adds ACH debit controls through Spending Mandates and Financial Account flow settings]]

