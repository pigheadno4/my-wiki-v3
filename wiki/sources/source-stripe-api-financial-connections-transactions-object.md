---
title: "Stripe — Financial Connections Transaction object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/transactions/object"
raw_files:
  - "stripe-api-financial-connections-transactions-object-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, transactions, bank-accounts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `financial_connections.transaction`. Its `account` identifies the Financial Connections Account that holds the transaction. The integer `amount` is in the smallest currency unit and `currency` is a supported lowercase three-letter ISO code (raw lines 29–50).

## Balance effect and refresh

| Status | Effect on the linked account |
| --- | --- |
| `pending` | The transaction is processing and does not yet affect the balance. |
| `posted` | The transaction has processed and affects the balance. |
| `void` | The transaction disappeared and no longer affects the balance. |

`status_transitions` gives status-change timestamps. `transacted_at` records when the transaction occurred and `updated` records the latest object update. `transaction_refresh` identifies the refresh that last updated or created the transaction (raw lines 52–74).

The non-live example shows `posted`, a posting timestamp and `void_at: null`. This is a bank-data object. Its status does not establish a Stripe payment, payout or settlement outcome (raw lines 9–27).

- [[source-stripe-financial-connections-transactions#November 2026 Financial Connections transactions]] — Transaction data subscriptions, refreshes, reading and retrieval scope.

## Related

- [[source-stripe-api-financial-connections-accounts-object]] — linked Account identity and permissions.
- [[source-stripe-api-financial-connections-accounts-refresh]] and [[source-stripe-api-financial-connections-accounts-subscribe]] — refresh operations.
- [[stripe-ach-direct-debit#Verification]] — distinct ACH linking and verification context.

## Raw Sources

- [[raw/stripe-api-financial-connections-transactions-object-2026-11-07|Financial Connections Transaction object, captured 2026-11-07]]
