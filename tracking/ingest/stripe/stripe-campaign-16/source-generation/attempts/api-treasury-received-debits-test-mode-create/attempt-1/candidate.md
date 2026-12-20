---
title: "November 2026 Test-Mode Create a Treasury ReceivedDebit API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_debits/test_mode_create"
raw_files:
  - "stripe-api-treasury-received-debits-test-mode-create-2026-11-07.md"
tags: [stripe, treasury, received-debits, test-helpers, api-reference]
---

## Simulate a third-party ReceivedDebit

`POST /v1/test_helpers/treasury/received_debits` simulates a third-party initiated debit and returns a test-mode ReceivedDebit. Stripe says third-party ReceivedDebits cannot be created directly in live mode. The helper requires an amount in cents, a supported lowercase ISO currency code, and the `financial_account` to debit. Description and initiating PaymentMethod details are optional. (Raw lines 5–19 and 72–96.)

> [!warning] Contradiction
> The parameter table marks `network` required and lists ACH as its sole value, while the accompanying prose says an unset `network` defaults to the PaymentMethod's preferred rail. The Endive request supplies `network=ach`, leaving omission behavior unresolved. Its non-live response shows `succeeded`, a Transaction, and a reversal deadline. Those values are illustrative, and the capture gives no specific error codes or live outcomes. (Raw lines 11–19, 61–70 and 83–86.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-received-debits|Received Debits API]]
- [[source-stripe-api-treasury-received-debits-object|ReceivedDebit Object]]
- [[source-stripe-api-treasury-received-credits-test-mode-create|Create a test-mode ReceivedCredit]]

## Raw Sources

- [[raw/stripe-api-treasury-received-debits-test-mode-create-2026-11-07|November 2026 Test-Mode Create a Treasury ReceivedDebit API reference]]
