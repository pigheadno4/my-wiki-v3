---
title: "Stripe — Adds regulatory receipt URLs to transactions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts"
raw_files:
  - "stripe-changelog-endive-2026-10-28-transaction-regulatory-receipts-2026-12-29.md"
---

## December 29, 2026 · Adds regulatory receipt URLs to transactions

Stripe’s October 28, 2026 Money Management v2 release (`2026-10-28.endive`) replaces flow-level `receipt_url` with `regulatory_receipt` on the corresponding `Transaction`. Stripe hosts receipts for transaction types regulated under its money transmission licenses.

- Migrate receipt reads from `Adjustment`, `InboundTransfer`, `OutboundPayment`, `OutboundTransfer`, `ReceivedCredit` and `ReceivedDebit`. List Transactions filtered by `flow` to find the corresponding records. If a flow has multiple transactions, their receipts contain the same information.
- If your connected accounts cannot access the Stripe Dashboard, you must make applicable receipts available through your product.
- Check `regulatory_receipt.url_expires_at` and call `refresh_regulatory_receipt` to generate a new URL when needed.
- Use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-transaction-regulatory-receipts-2026-12-29|Adds regulatory receipt URLs to transactions, December 29]] · What’s new, lines 9–15. Impact, line 19. Changes, lines 21–69. Upgrade, lines 71–159.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-transaction-regulatory-receipts-2026-12-29|December 29, 2026 · Adds regulatory receipt URLs to transactions]]

