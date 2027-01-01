---
title: "Stripe — Adds a specific failure reason for transaction limit errors on Payout Intents"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents-2026-12-29.md"
---

## December 29, 2026 · Adds a specific failure reason for transaction limit errors on Payout Intents

Stripe Money Management v2 `2026-12-16.endive` adds `transaction_limit_exceeded` to `PayoutIntent.next_action.handle_failure.failure_reason` when a payout exceeds the sender’s amount limit for the selected rail. Stripe says the API previously reported this condition as an unknown failure.

Check `failure_reason` for the new value. When present, use the optional `next_action.handle_failure.failure_message` to show users the limit details and how to resolve the failure.

To upgrade, check the API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct API requests, update webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents-2026-12-29|Adds a specific failure reason for transaction limit errors on Payout Intents, December 29]] · What’s new and Impact, lines 9–15. Changes, lines 17–85. Upgrade, lines 87–175.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents-2026-12-29|December 29, 2026 · Adds a specific failure reason for transaction limit errors on Payout Intents]]

