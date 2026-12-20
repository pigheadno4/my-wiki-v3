---
title: "November 2026 Create a Stripe Money Management v2 Inbound Transfer"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/inbound-transfers/create"
raw_files:
  - "stripe-api-v2-money-management-inbound-transfers-create-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Pull bank funds into a Financial Account

`POST /v2/money_management/inbound_transfers` pulls funds from a bank account into a Financial Account. Per-transfer and rolling weekly limits vary by account and rail. Required `amount` specifies amount and currency; required `from` identifies the verified bank credential to debit; required `to` identifies the receiving Financial Account and currency. `description` is optional and freeform. The endpoint returns an Inbound Transfer object (raw lines 5–14, 91–107).

## Eligibility and errors

The origin may fail if its PaymentMethod type is unsupported, the tokenized account is no longer transactable, or the PaymentMethod is unverified. When the scheme requires an active mandate, such as UK Bacs, an active InboundTransferMandate must authorize Stripe to debit the PaymentMethod. The table also documents account type or property limitations, risk, legal and regulatory restrictions, and an HTTP 400 `unsupported_operation_with_managed_financial_account` when creation uses a managed account. The code `inbound_transfer_from_closed_financial_account_unsupported` contains `from`, while its description says the transfer is made **to** a closed Financial Account. Keep the operation's code and description together (raw lines 109–121).

The 404 rows distinguish a missing origin PaymentMethod, missing destination Financial Account and generic `not_found`. The 409 `idempotency_error` describes a retry with changed request parameters (raw lines 122–125).

## Endive example

The `2026-10-28.endive` fixture uses a US bank account credential and USD. Its illustrated history contains `bank_debit_queued`, `bank_debit_processing` and `bank_debit_succeeded`. The capture supplies no general transfer timing guarantee (raw lines 11–29, 33–89).

> [!warning] Contradiction
> The example uses test-prefixed transfer and account IDs and shows `livemode=true`. This fixture leaves the live outcome unverified (raw lines 33–89).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Inbound Transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers-object]]
- [[stripe-treasury-money-movement#Inbound Transfers]]
- [[source-stripe-api-treasury-inbound-transfers-create]] for v1 Create.

## Raw Sources

- [[raw/stripe-api-v2-money-management-inbound-transfers-create-2026-11-07|Create an Inbound Transfer API reference]]
