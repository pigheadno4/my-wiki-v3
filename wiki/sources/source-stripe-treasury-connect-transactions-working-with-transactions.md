---
title: "Stripe — Working with Transactions in Treasury for platforms v2"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/transactions/working-with-transactions"
raw_files:
  - "stripe-treasury-connect-transactions-working-with-transactions-2026-11-07.md"
tags: [stripe, treasury-transactions]
---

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

- [[raw/stripe-treasury-connect-transactions-working-with-transactions-2026-11-07|treasury/connect/transactions/working-with-transactions · 2026-11-07]]
