---
title: "Stripe — Working with Transactions in Treasury for platforms v2"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/transactions/working-with-transactions"
raw_files:
  - "stripe-treasury-connect-transactions-working-with-transactions-2026-12-29.md"
  - "stripe-treasury-connect-transactions-working-with-transactions-2026-11-07.md"
tags: [stripe, treasury-transactions]
---

## December 29, 2026 · Working with Transactions

Platforms can track financial account movements through Stripe’s thin `v2.money_management.transaction.created` and `v2.money_management.transaction.updated` events. Stripe creates transactions automatically, and platforms must offer receipts and present disclosures to connected accounts’ customers who participate in regulated transactions.

- Retrieve the transaction through `related_object.url` and use `flow.type` to find the matching source resource ID. `pending` indicates an inbound or outbound pending balance impact. `posted` affects only `available`, while `void` leaves all impacts zero. Both are terminal.
- When `regulatory_receipt.status` is `available`, use `regulatory_receipt.url` until `regulatory_receipt.url_expires_at`. Provide the URL to connected accounts without Dashboard access for retrieval in your product. Don’t store it. Call `refresh_regulatory_receipt` for `url_expired` or to opt in when `not_applicable` makes a receipt optional.

November 7, 2026 listed only the creation event and ended with transaction statuses (L15–21, L55–65). December 29, 2026 also lists the update event and documents regulatory receipt obligations and URL handling (L17–24, L70–78). Both retain thin-event retrieval, source tracing and status rules (November L21–65, December L24–68). The retrieval examples moved from `2026-10-28.preview` to `2026-12-16.preview` (November L34, L51, December L37, L54).

Evidence — [[raw/stripe-treasury-connect-transactions-working-with-transactions-2026-12-29|Working with Transactions, December 29]] · Listen for transaction webhooks L15–41, Identify the source flow L43–56, Transaction statuses L58–68, Regulatory receipts L70–78

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury for platforms v2 preview guide described how platforms could track money movement on connected accounts’ financial accounts. Stripe automatically created Transaction ledger records when flows moved funds into or out of an account. Platforms could use those records for activity feeds and reconciliation but could not create them directly (L7–L11).

## Key takeaways and detail locators

- When a flow created a transaction, Stripe sent a thin `v2.money_management.transaction.created` event. Its `related_object` supplied the transaction ID, type and URL. Retrieving `related_object.url` returned the full transaction, including its amount, balance impact, status and originating flow (L19–L21, L29–L38).
- The guide used `flow.type` to select the matching field containing the source resource ID. For `outbound_payment`, it used `flow.outbound_payment` to retrieve the OutboundPayment for details such as the recipient, delivery method and payment status (L42–L49).
- Both retrieval examples used bearer authentication, `Stripe-Version: 2026-10-28.preview` and a `Stripe-Context` header carrying the context ID (L31–L36, L48–L53).
- While `pending`, the transaction was in progress and either `inbound_pending` or `outbound_pending` was non-zero. At `posted`, the transaction was complete and only `available` was non-zero (L61–L62).
- At `void`, the transaction had been canceled or reversed before posting and all balance impact values were zero. Both `posted` and `void` were terminal. Stripe added no further entries after either state (L62–L65).

## Related

- [[stripe]]
- [[stripe-treasury-transactions]]

## Raw Sources

- [[raw/stripe-treasury-connect-transactions-working-with-transactions-2026-12-29|December 29, 2026 · Working with Transactions]]

- [[raw/stripe-treasury-connect-transactions-working-with-transactions-2026-11-07|treasury/connect/transactions/working-with-transactions · 2026-11-07]]
