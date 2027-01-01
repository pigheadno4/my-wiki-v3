---
title: "Stripe — Moves hosted regulatory receipt URL to Transactions"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/moves-hosted-regulatory-receipt-url-to-transactions"
raw_files:
  - "stripe-changelog-endive-2026-12-16-moves-hosted-regulatory-receipt-url-to-transactions-2026-12-29.md"
---

## December 29, 2026 · Moves hosted regulatory receipt URL to Transactions

Stripe removes `receipt_url` from six Money Management v2 resources and moves hosted regulatory receipt access exclusively to `Transaction.regulatory_receipt.url`. The breaking-change section names `2026-12-16`, while the API references and REST upgrade instructions specify `2026-12-16.preview`.

- Replace reads of `receipt_url` on `OutboundPayment`, `OutboundTransfer`, `InboundTransfer`, `ReceivedCredit`, `ReceivedDebit` and `Adjustment` with a Transaction lookup filtered by `flow` using the flow object’s ID.
- Check `regulatory_receipt.status` first. Only `available` supplies a URL. For `pending`, `not_applicable` and `url_expired`, `url` is null. Multiple Transactions for one flow have separate URLs with identical receipt information.
- The URL expires at `regulatory_receipt.url_expires_at`. Call `refresh_regulatory_receipt` for a new URL instead of storing it long term.
- Check the current API version in Workbench, upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific instructions also specify a Workbench upgrade and a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-moves-hosted-regulatory-receipt-url-to-transactions-2026-12-29|Moves hosted regulatory receipt URL to Transactions, December 29]] · What’s new (L9–11), Why is this a breaking change? (L15), Impact (L19–23), Changes (L25–73) and Upgrade (L75–163).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-moves-hosted-regulatory-receipt-url-to-transactions-2026-12-29|December 29, 2026 · Moves hosted regulatory receipt URL to Transactions]]

