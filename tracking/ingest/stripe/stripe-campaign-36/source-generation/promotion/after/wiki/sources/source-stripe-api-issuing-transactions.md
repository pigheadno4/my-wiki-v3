---
title: "Stripe Issuing — Transactions API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/transactions"
raw_files:
  - "stripe-api-issuing-transactions-2026-11-07.md"
tags: [stripe, issuing, transactions, api, events, test-mode]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes an Issuing Transaction as issued-card activity that moves funds into or out of the Stripe account, including a completed purchase or refund. See the [Issued card transactions guide](https://docs.stripe.com/issuing/purchases/transactions.md) and the separate [[source-stripe-api-issuing-authorizations-object|Authorization object]] (raw lines 44–46).

- [[source-stripe-issuing-credit-manage-credit-terms]] — November 2026 Stripe guide — Manage credit terms.

## Transaction events

- `issuing_transaction.created` — an Issuing Transaction is created.
- `issuing_transaction.updated` — an Issuing Transaction is updated.
- `issuing_transaction.purchase_details_receipt_updated` — an Issuing Transaction is updated with receipt data.

The family does not say whether the receipt-specific event is accompanied by the generic update event. See raw lines 33–42 and [[source-stripe-api-events-types]].

> [!warning] Contradiction
> The November 2026 processor-only integration guide prints `issuing_transaction.create`. This API reference lists `issuing_transaction.created` (processor-only guide raw line 73 and API reference raw line 35). See [[source-stripe-issuing-processor-only-integration-guide#Authorization, holds, and clearing]].

- [[raw/stripe-changelog-acacia-2024-10-28-issuing-transactions-updated-receipt-event-2026-11-07]] — 2024-10-28.acacia reference. Issuing Transaction receipt update event and WebhookEndpoint registration enum.

## Test-mode transaction helpers

These paths are listed under `POST /v1/test_helpers/issuing/transactions/` (raw lines 21–31):

- [[source-stripe-api-issuing-transactions-test-mode-create-force-capture|Force capture]] — `create_force_capture`.
- [[source-stripe-api-issuing-transactions-test-mode-create-unlinked-refund|Unlinked refund]] — `create_unlinked_refund`.
- [[source-stripe-api-issuing-transactions-test-mode-refund|Refund a test-mode transaction]] — `{id}/refund`.

See [[source-stripe-api-issuing-transactions-object]] for Transaction attributes and [[stripe-issuing#Authorizations and transactions]] for issuer flow.

- [[source-stripe-api-issuing-transactions-object#June 2024 Issuing Transaction purchase details]] — 2024-06-20 reference. June 2024 Issuing Transaction purchase-details field migration.

## Related raw API references

The standard update and read paths are listed at raw lines 7–19:

- [[raw/stripe-api-issuing-transactions-update-2026-11-07|Update a Transaction — POST /v1/issuing/transactions/{id}]].
- [[raw/stripe-api-issuing-transactions-retrieve-2026-11-07|Retrieve a Transaction — GET /v1/issuing/transactions/{id}]].
- [[raw/stripe-api-issuing-transactions-list-2026-11-07|List Transactions — GET /v1/issuing/transactions]].

- [[source-stripe-issuing-funding-post-fund]] — November 2026 Stripe guide — Postfund your integration with Stripe.

## Raw Sources

- [[raw/stripe-api-issuing-transactions-2026-11-07|Issuing Transactions API family, captured 2026-11-07]]
