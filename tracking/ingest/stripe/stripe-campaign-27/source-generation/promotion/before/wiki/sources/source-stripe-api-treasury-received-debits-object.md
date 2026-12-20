---
title: "November 2026 Treasury ReceivedDebit Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_debits/object"
raw_files:
  - "stripe-api-treasury-received-debits-object-2026-11-07.md"
tags: [stripe, treasury, received-debits, api-reference]
---

## Approved and declined ReceivedDebits

A `treasury.received_debit` is created in `succeeded` if approved or `failed` if declined. A declined debit creates no Transaction and exposes its reason via `failure_code`. The listed codes are `account_closed`, `account_frozen`, `insufficient_funds`, `international_transaction`, and `other`. The associated Transaction is nullable and expandable. (Raw lines 63–67, 78–94 and 121–131.)

- [[raw/stripe-changelog-acacia-2024-09-30-ef-features-2026-11-07]] — Acacia note centered on ReceivedDebit. Its REST table adds `international_transaction` to both ReceivedDebit and ReceivedCredit failure_code (raw lines 19–22).

## Account, network, and reversal fields

The nullable `financial_account` identifies the account funds were pulled from. The object describes initiating PaymentMethod details, linked flows, the amount in cents, and rails `ach`, `card`, and `stripe`. The nullable hosted regulatory receipt URL is provided for movements considered regulated under Stripe's money transmission licenses. Nullable `reversal_details` describes when the debit may be reversed. The non-live ACH fixture shows an approved debit and an example reversal deadline, with no general reversal window established. (Raw lines 9–56, 66–67 and 96–119.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Received Credits and Debits|Treasury Received Credits and Debits]]
- [[source-stripe-api-treasury-received-debits|Received Debits API]]
- [[source-stripe-api-treasury-debit-reversals-object|Treasury DebitReversal Object]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]
- [[source-stripe-api-issuing-disputes-create|Issuing Dispute creation reference]]

- [[raw/stripe-api-treasury-received-debits-list-2026-11-07]] — List Treasury Received Debits through the scoped Financial Account route.

- [[raw/stripe-api-treasury-received-debits-retrieve-2026-11-07]] — Received Debits Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-treasury-received-debits-object-2026-11-07|November 2026 Treasury ReceivedDebit Object reference]]
