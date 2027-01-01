---
title: "November 2026 Treasury InboundTransfer Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers/object"
raw_files:
  - "stripe-api-treasury-inbound-transfers-object-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, api-reference]
---

## InboundTransfer lifecycle and returns

A `treasury.inbound_transfer` identifies the FinancialAccount receiving funds and exposes the nullable origin PaymentMethod to debit and its nullable details. The amount is documented in cents. `cancelable` is true if the transfer can be canceled. Some payment networks do not support the statement descriptor. (Raw lines 13–31, 39–40 and 54–64.)

The transfer is `processing` after creation while pending. It becomes `succeeded` once funds are confirmed and a Transaction is created and posted, or `failed` if the transfer fails. The enum also includes `canceled`. A return after success sets the separate nullable `returned` flag to true. Nullable `failure_details` is populated when `status=failed` or `returned=true`. The object also includes status-transition timestamps and a nullable, expandable associated Transaction. (Raw lines 36–37 and 60–78.)

The JSON example is empty. Field descriptions supply the lifecycle contract and leave detailed failure reasons and return timing to other references. (Raw lines 9–11, 36–37 and 60–78.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Inbound Transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers API]]
- [[source-stripe-api-treasury-inbound-transfers-cancel|Cancel an InboundTransfer]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return|Test-mode InboundTransfer Return]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-object-2026-11-07|November 2026 Treasury InboundTransfer Object reference]]
