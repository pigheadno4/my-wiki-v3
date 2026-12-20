---
title: "November 2026 Stripe Money Management v2 Financial Address Credit Simulation"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/financial-addresses/credit"
raw_files:
  - "stripe-api-v2-money-management-financial-addresses-credit-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Simulate a Sandbox credit

`POST /v2/money_management/test_helpers/financial_addresses/{id}/credit` simulates adding virtual funds to a Financial Address in a Sandbox. Required `amount` contains value and currency. Required `network` accepts `ach`, `chaps`, `fedwire`, `fps`, `rtp` and `sepa`, and is reflected in the resulting ReceivedCredit. Optional `statement_descriptor` populates the eventual ReceivedCredit's descriptor. The immediate return is a Financial Address Credit Simulation object (raw lines 5–22, 34–65).

> [!warning] Contradiction
> The Endive request uses a test Financial Address and the example returns a Simulation with `status=accepted` and `livemode=true`. The prose explicitly scopes the operation to a Sandbox and the table lists `financial_addresses_api_only_in_sandbox`. The illustrated acceptance leaves final credit completion and live availability unverified (raw lines 7, 11–32, 63–80).

- [[source-stripe-api-v2-money-management-received-credits-object#May 2026 preview CHAPS financial addresses and received credits]] — 2026-05-27.preview reference. Dated CHAPS Received Credit and Financial Address sandbox test scope.

## Documented errors

The 400 table distinguishes unsupported balance currency, unsupported Financial Account currency, disabled or restricted Financial Account capabilities, inactive Financial Address, Sandbox scope, and missing or inactive storer capabilities. It lists generic 404 `not_found` and 409 `idempotency_error` for retrying with different request parameters (raw lines 67–80).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Financial address credit simulation]]
- [[source-stripe-api-v2-money-management-financial-addresses]]
- [[source-stripe-api-v2-money-management-received-credits-object]]
- [[stripe-treasury-financial-accounts#Balances and financial addresses]]
- [[source-stripe-api-treasury-received-credits-test-mode-create]] for the separate v1 ReceivedCredit test helper.

- [[raw/stripe-api-v2-money-management-financial-addresses-credit-simulation-object-2026-11-07]] — The v2 Financial Address credit simulation response object and fixture lifecycle.

## Raw Sources

- [[raw/stripe-api-v2-money-management-financial-addresses-credit-2026-11-07|Credit a Financial Address API reference]]
