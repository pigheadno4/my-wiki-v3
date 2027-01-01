---
title: "November 2026 Treasury InboundTransfer Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-v1-treasury-ach-return-codes-2026-11-07.md"
  - "stripe-changelog-acacia-2024-11-20-inbound-transfers-optional-pm-2026-11-07.md"
  - "stripe-api-treasury-inbound-transfers-object-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, api-reference]
---

## InboundTransfer lifecycle and returns

A `treasury.inbound_transfer` identifies the FinancialAccount receiving funds and exposes the nullable origin PaymentMethod to debit and its nullable details. The amount is documented in cents. `cancelable` is true if the transfer can be canceled. Some payment networks do not support the statement descriptor. (Raw lines 13–31, 39–40 and 54–64.)

- [[source-stripe-api-treasury-inbound-transfers-cancel#Cancel an existing InboundTransfer]] — Cancel an Inbound Transfer that can still be canceled, using the separately documented operation.

The transfer is `processing` after creation while pending. It becomes `succeeded` once funds are confirmed and a Transaction is created and posted, or `failed` if the transfer fails. The enum also includes `canceled`. A return after success sets the separate nullable `returned` flag to true. Nullable `failure_details` is populated when `status=failed` or `returned=true`. The object also includes status-transition timestamps and a nullable, expandable associated Transaction. (Raw lines 36–37 and 60–78.)

> [!warning] Contradiction
> The Object description says returned transfers have failure details (raw lines 36–37). The non-live Return fixture shows `returned=true` with `failure_details: null` (Return raw lines 28, 34 and 61). The captures leave the cause unresolved. See [[source-stripe-api-treasury-inbound-transfers-test-mode-return#Simulate return after success]].

The JSON example is empty. Field descriptions supply the lifecycle contract and leave detailed failure reasons and return timing to other references. (Raw lines 9–11, 36–37 and 60–78.)

### November 2024 Acacia InboundTransfer origin payment method

The `2024-11-20.acacia` REST table changes Treasury v1 `InboundTransfer.origin_payment_method` from `string` to `nullable(string)` on the response resource. The prose relates the change to other money movement rails such as check deposits and says ACH Inbound Transfers still require and return `origin_payment_method`. The prose hyperlink's fragment names `origin_payment_method_details`. The REST table names `origin_payment_method` as the changed field (changelog raw lines 5–23, 61–68).

See [[source-stripe-api-treasury-inbound-transfers-create|InboundTransfer Create]] for the separate v1 input requirements. The changelog records a response change and supplies no check-deposit Create workflow. The [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] provides version navigation.

### September 2026 Endive Treasury ACH return codes

The September 30, 2026 Endive changelog adds the raw ACH return code and reason when available on these Treasury v1 responses (changelog raw lines 9–13).

| Resource and condition | Raw ACH details | Existing normalized code |
| --- | --- | --- |
| Returned [[source-stripe-api-treasury-outbound-payments-object#OutboundPayment lifecycle and destination arrival\|OutboundPayment]] or [[source-stripe-api-treasury-outbound-transfers-object#OutboundTransfer lifecycle and destination arrival\|OutboundTransfer]] | `returned_details.network_details.ach` | `returned_details.code` |
| Failed or returned InboundTransfer | `failure_details.network_details.ach` | `failure_details.code` |

Stripe says integrations that only use normalized codes require no change for this addition. Direct REST without an SDK uses `Stripe-Version: 2026-09-30.endive` for the upgrade (changelog raw lines 13–24). The changelog does not enumerate ACH return codes or prescribe retries. Its qualifier “when available” leaves individual field presence and the separate InboundTransfer fixture discrepancy above unresolved.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Inbound Transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers API]]
- [[source-stripe-api-treasury-inbound-transfers-cancel|Cancel an InboundTransfer]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return|Test-mode InboundTransfer Return]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]

- [[raw/stripe-api-treasury-inbound-transfers-list-2026-11-07]] — List Inbound Transfers with the required Financial Account and optional status filter. The List introduction and v1 family describe different movement directions.

- [[raw/stripe-api-treasury-inbound-transfers-retrieve-2026-11-07]] — Inbound Transfers Retrieve endpoint.

- [[raw/stripe-api-treasury-inbound-transfers-test-mode-succeed-2026-11-07]] — Test helper for Inbound Transfers, succeed operation.

- [[source-stripe-api-treasury-financial-account-features-object]] — Separate Treasury Financial Account Features object and detailed status fields.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-v1-treasury-ach-return-codes-2026-11-07|September 30, 2026 Endive Treasury v1 ACH return codes changelog]]
- [[raw/stripe-changelog-acacia-2024-11-20-inbound-transfers-optional-pm-2026-11-07|Treasury InboundTransfer origin PaymentMethod, 2024-11-20.acacia]]
- [[raw/stripe-api-treasury-inbound-transfers-object-2026-11-07|November 2026 Treasury InboundTransfer Object reference]]
