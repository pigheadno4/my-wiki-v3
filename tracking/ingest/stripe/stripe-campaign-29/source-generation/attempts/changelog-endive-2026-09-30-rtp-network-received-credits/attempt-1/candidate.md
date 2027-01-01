---
title: "November 2026 Treasury ReceivedCredit Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_credits/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-rtp-network-received-credits-2026-11-07.md"
  - "stripe-api-treasury-received-credits-object-2026-11-07.md"
tags: [stripe, treasury, received-credits, api-reference]
---

## Approved and declined ReceivedCredits

A `treasury.received_credit` is created in `succeeded` if approved or `failed` if declined. Decline creates no Transaction and exposes a nullable `failure_code`. The listed codes are `account_closed`, `account_frozen`, `international_transaction`, and `other`. The associated Transaction is nullable and expandable. (Raw lines 63–67, 78–91 and 120–130.)

- [[raw/stripe-changelog-acacia-2024-09-30-ef-features-2026-11-07]] — Acacia note centered on ReceivedDebit. Its REST table adds `international_transaction` to both ReceivedDebit and ReceivedCredit failure_code (raw lines 19–22).

## Account, network, and reversal fields

The receiving FinancialAccount is nullable. The object describes the initiating PaymentMethod, linked flows, the amount in cents, and rails `ach`, `card`, `rtp`, `stripe`, and `us_domestic_wire`. A nullable hosted receipt URL is provided when the movement is considered regulated under Stripe's money transmission licenses. Nullable `reversal_details` describes when the credit may be reversed. The non-live successful ACH example shows a reversal deadline and no restricted reason. The fixture supplies no universal deadline or eligibility rule. (Raw lines 9–56, 66–73 and 93–118.)

- [[source-stripe-api-treasury-financial-accounts#January 2025 Acacia multiple Treasury Financial Accounts]] — 2025-01-27.acacia reference. Multiple Treasury v1 Financial Accounts, closure and linked-transfer field additions.

### September 2026 Endive Treasury Received Credit RTP network

In `2026-09-30.endive`, funds received in a Treasury v1 Financial Account over The Clearing House’s Real-Time Payments network produce a ReceivedCredit with `network=rtp`. Its ABA financial address lists `rtp` in `supported_networks` where available. The separate [[source-stripe-api-treasury-received-credits-test-mode-create#Simulate a third-party ReceivedCredit|test helper]] accepts `network: "rtp"` to simulate an incoming credit in test mode. See [[source-stripe-api-treasury-financial-accounts-object#Balances and financial addresses|Financial Account balances and addresses]] for the address route. The REST table lists both response surfaces and the test-helper input. The two returned network enums are open, so strict readers need to handle `rtp` (changelog raw lines 9–27).

Stripe describes RTP as settling within seconds, available around the clock, and irrevocable. It says RTP Received Credits cannot be reversed and report `reversal_details.restricted_reason=network_restricted`. Direct REST uses `Stripe-Version: 2026-09-30.endive` for the upgrade. The release gives no universal settlement SLA, account-specific eligibility, outbound RTP authority, or live result from the test helper (changelog raw lines 9–19 and 67–76).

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

- [[raw/stripe-changelog-endive-2026-09-30-rtp-network-received-credits-2026-11-07|September 30, 2026 Endive Treasury RTP Received Credit changelog]]
- [[raw/stripe-api-treasury-received-credits-object-2026-11-07|November 2026 Treasury ReceivedCredit Object reference]]
