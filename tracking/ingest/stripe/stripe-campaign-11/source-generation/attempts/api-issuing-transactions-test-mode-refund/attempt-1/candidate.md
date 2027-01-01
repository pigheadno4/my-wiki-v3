---
title: "Stripe Issuing — Refund a test-mode transaction"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/transactions/test_mode_refund"
raw_files:
  - "stripe-api-issuing-transactions-test-mode-refund-2026-11-07.md"
tags: [stripe, issuing, transactions, refunds, test-mode, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/transactions/{id}/refund` for refunding a test-mode Issuing Transaction. The original Transaction ID is required. Optional integer `refund_amount` is in the smallest currency unit. The parameter prose refers to a supplied currency or the Card currency by default, but the table does not list a currency field or say what happens if `refund_amount` is omitted (raw lines 5–16 and 59–65).

## Returned capture and new refund

The immediate response is the original `capture` Transaction selected by the URL. The operation creates a separate `refund` Transaction. To find it, the reference directs readers to retrieve the Authorization for related Transaction IDs, list Transactions or listen for `issuing_transaction.created` (raw line 69).

The `2026-10-28.endive` example sends `refund_amount=1000`. Its non-live response shows the original capture with amount `-1000` USD. The new refund is not shown. See [[source-stripe-api-issuing-transactions-object#Capture, refund and reversal signs]] for amount-sign rules (raw lines 9–57).

## Related

- [[source-stripe-api-issuing-transactions#Test-mode transaction helpers]] — separate transaction test helpers and event scope.
- [[source-stripe-api-issuing-transactions-test-mode-create-unlinked-refund]] — test refund without an original Transaction ID.
- [[stripe-issuing#Testing and shipping]] — issuer test context.

## Related raw API references

- [[raw/stripe-api-issuing-authorizations-retrieve-2026-11-07|Retrieve an Issuing Authorization]] — lookup by Authorization.
- [[raw/stripe-api-issuing-transactions-list-2026-11-07|List Issuing Transactions]] — lookup by collection.

## Raw Sources

- [[raw/stripe-api-issuing-transactions-test-mode-refund-2026-11-07|Refund a test-mode Issuing Transaction, captured 2026-11-07]]
