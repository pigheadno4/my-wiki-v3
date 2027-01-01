---
title: "November 2026 Treasury ReceivedDebit Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_debits/object"
raw_files:
  - "stripe-changelog-clover-2026-01-28-treasury-received-debit-linked-flows-topup-2026-11-07.md"
  - "stripe-api-treasury-received-debits-object-2026-11-07.md"
tags: [stripe, treasury, received-debits, api-reference]
---

## Approved and declined ReceivedDebits

A `treasury.received_debit` is created in `succeeded` if approved or `failed` if declined. A declined debit creates no Transaction and exposes its reason via `failure_code`. The listed codes are `account_closed`, `account_frozen`, `insufficient_funds`, `international_transaction`, and `other`. The associated Transaction is nullable and expandable. (Raw lines 63–67, 78–94 and 121–131.)

- [[raw/stripe-changelog-acacia-2024-09-30-ef-features-2026-11-07]] — Acacia note centered on ReceivedDebit. Its REST table adds `international_transaction` to both ReceivedDebit and ReceivedCredit failure_code (raw lines 19–22).

- [[source-stripe-api-changelog#June 2026 preview Received Debit inactive capability]] — 2026-06-24.preview reference. Dated Money Management v2 Received Debit failure reason and separate Treasury v1 scope.

## Account, network, and reversal fields

The nullable `financial_account` identifies the account funds were pulled from. The object describes initiating PaymentMethod details, linked flows, the amount in cents, and rails `ach`, `card`, and `stripe`. The nullable hosted regulatory receipt URL is provided for movements considered regulated under Stripe's money transmission licenses. Nullable `reversal_details` describes when the debit may be reversed. The non-live ACH fixture shows an approved debit and an example reversal deadline, with no general reversal window established. (Raw lines 9–56, 66–67 and 96–119.)

### January 2026 Clover ReceivedDebit top-up linkage

The January 28, 2026 Clover changelog adds `linked_flows.topup` to the Treasury v1 `ReceivedDebit` object. When a top-up moves funds from a Financial Account to a Stripe balance, the field gives the ID of the top-up that created the debit. The REST change table lists the field on the object, and the upgrade instructions specify `Stripe-Version: 2026-01-28.clover` (changelog raw lines 9–21 and 67–74).

The linked ID identifies the source of the debit. See [[source-stripe-api-topups-object#Status and reconciliation|Top-up status and reconciliation]] for the independent state lookup and [[stripe-treasury-money-movement#Received Credits and Debits|Treasury debit routing]] for the v1 context.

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

- [[raw/stripe-changelog-clover-2026-01-28-treasury-received-debit-linked-flows-topup-2026-11-07|January 2026 Clover Treasury ReceivedDebit top-up linkage changelog]]
- [[raw/stripe-api-treasury-received-debits-object-2026-11-07|November 2026 Treasury ReceivedDebit Object reference]]
