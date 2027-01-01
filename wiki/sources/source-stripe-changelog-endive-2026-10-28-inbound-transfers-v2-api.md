---
title: "Stripe — Adds support for the Inbound Transfers v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/inbound-transfers-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-10-28-inbound-transfers-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds support for the Inbound Transfers v2 API

Stripe’s October 28, 2026 `2026-10-28.endive` release note adds `Inbound Transfers v2` for pulling funds from an external bank account into a financial account through ACH Direct Debit. Integrations can create, retrieve and list transfers and track six distinct events.

- The `v2.money_management.inbound_transfer` events distinguish `bank_debit_queued`, `bank_debit_processing`, `bank_debit_succeeded`, `bank_debit_failed`, `bank_debit_returned` and `available`. Use `available` to identify when funds become available. Debit success alone does not establish availability.
- Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific SDK instructions also direct readers to perform the upgrade in Workbench and describe a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-inbound-transfers-v2-api-2026-12-29|Adds support for the Inbound Transfers v2 API, December 29]] · What’s new, lines 9–24. Impact, line 28. Changes, lines 30–142. Upgrade, REST API lines 146–155 and language-specific SDK instructions lines 157–232.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-inbound-transfers-v2-api-2026-12-29|December 29, 2026 · Adds support for the Inbound Transfers v2 API]]

