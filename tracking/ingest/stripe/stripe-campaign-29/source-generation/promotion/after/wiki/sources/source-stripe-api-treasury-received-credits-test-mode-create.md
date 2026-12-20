---
title: "November 2026 Test-Mode Create a Treasury ReceivedCredit API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_credits/test_mode_create"
raw_files:
  - "stripe-api-treasury-received-credits-test-mode-create-2026-11-07.md"
tags: [stripe, treasury, received-credits, test-helpers, api-reference]
---

## Simulate a third-party ReceivedCredit

`POST /v1/test_helpers/treasury/received_credits` returns a test-mode ReceivedCredit simulating one initiated by a third party. Stripe says third-party ReceivedCredits cannot be created directly in live mode. The helper requires an amount in cents, a supported lowercase ISO currency code, and the destination `financial_account`. Description and initiating PaymentMethod details are optional. (Raw lines 5–19 and 72–98.)

> [!warning] Contradiction
> The parameter table marks `network` required and lists ACH, RTP, and US domestic wire, but the accompanying text says an unset `network` defaults to the PaymentMethod's preferred rail. The Endive request supplies `network=ach`, so the capture leaves omission behavior unresolved. The non-live response illustrates a successful ACH credit, with no guarantee of eligibility, outcome, or reversal deadline. (Raw lines 11–19, 61–70 and 83–88.)

- [[source-stripe-api-treasury-received-credits-object#September 2026 Endive Treasury Received Credit RTP network]] — 2026-09-30.endive reference. Dated Treasury v1 RTP network readback and separate simulator scope.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-received-credits|Received Credits API]]
- [[source-stripe-api-treasury-received-credits-object|ReceivedCredit Object]]
- [[source-stripe-api-treasury-received-debits-test-mode-create|Create a test-mode ReceivedDebit]]

- [[source-stripe-api-v2-money-management-financial-addresses-credit]] — Separate v2 Financial Address test credit. The v1 Received Credit helper has its own resource and outcome scope.

## Raw Sources

- [[raw/stripe-api-treasury-received-credits-test-mode-create-2026-11-07|November 2026 Test-Mode Create a Treasury ReceivedCredit API reference]]
