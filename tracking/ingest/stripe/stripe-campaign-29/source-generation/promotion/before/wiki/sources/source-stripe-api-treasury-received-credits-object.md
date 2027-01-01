---
title: "November 2026 Treasury ReceivedCredit Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_credits/object"
raw_files:
  - "stripe-api-treasury-received-credits-object-2026-11-07.md"
tags: [stripe, treasury, received-credits, api-reference]
---

## Approved and declined ReceivedCredits

A `treasury.received_credit` is created in `succeeded` if approved or `failed` if declined. Decline creates no Transaction and exposes a nullable `failure_code`. The listed codes are `account_closed`, `account_frozen`, `international_transaction`, and `other`. The associated Transaction is nullable and expandable. (Raw lines 63–67, 78–91 and 120–130.)

- [[raw/stripe-changelog-acacia-2024-09-30-ef-features-2026-11-07]] — Acacia note centered on ReceivedDebit. Its REST table adds `international_transaction` to both ReceivedDebit and ReceivedCredit failure_code (raw lines 19–22).

## Account, network, and reversal fields

The receiving FinancialAccount is nullable. The object describes the initiating PaymentMethod, linked flows, the amount in cents, and rails `ach`, `card`, `rtp`, `stripe`, and `us_domestic_wire`. A nullable hosted receipt URL is provided when the movement is considered regulated under Stripe's money transmission licenses. Nullable `reversal_details` describes when the credit may be reversed. The non-live successful ACH example shows a reversal deadline and no restricted reason. The fixture supplies no universal deadline or eligibility rule. (Raw lines 9–56, 66–73 and 93–118.)

- [[source-stripe-api-treasury-financial-accounts#January 2025 Acacia multiple Treasury Financial Accounts]] — 2025-01-27.acacia reference. Multiple Treasury v1 Financial Accounts, closure and linked-transfer field additions.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Received Credits and Debits|Treasury Received Credits and Debits]]
- [[source-stripe-api-treasury-received-credits|Treasury Received Credits API]]
- [[source-stripe-api-treasury-received-credits-test-mode-create|Create a test-mode ReceivedCredit]]
- [[source-stripe-api-treasury-credit-reversals-object|Treasury CreditReversal Object]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]

- [[raw/stripe-api-treasury-received-credits-list-2026-11-07]] — List Received Credits using the documented Financial Account, linked flow, and status filters.

- [[raw/stripe-api-treasury-received-credits-retrieve-2026-11-07]] — Received Credits Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-treasury-received-credits-object-2026-11-07|November 2026 Treasury ReceivedCredit Object reference]]
