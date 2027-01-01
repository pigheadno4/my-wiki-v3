---
title: "November 2026 Create a Stripe Money Management v2 Inbound Transfer"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/inbound-transfers/create"
raw_files:
  - "stripe-api-v2-money-management-inbound-transfers-create-2026-12-29.md"
  - "stripe-api-v2-money-management-inbound-transfers-create-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## December 29, 2026 · Create an Inbound Transfer

`POST /v2/money_management/inbound_transfers` pulls funds from a verified bank account into a Financial Account and returns an `InboundTransfer` object. Callers can attach structured key-value pairs using optional `metadata`.

Supply `amount` for the amount and currency, `from` for the verified bank credential and `to` for the receiving Financial Account and currency. Per-transfer and rolling weekly limits vary by account and payment rail. If the scheme requires a mandate, an active `InboundTransferMandate` must authorize Stripe to debit the PaymentMethod. Creation with a managed account returns HTTP 400.

> [!warning] Contradiction
> The code `inbound_transfer_from_closed_financial_account_unsupported` says `from`, but its description identifies a closed destination Financial Account (L118). The response example combines test-prefixed IDs with `livemode=true` (L35, L50, L59, L87). Its successful debit history establishes neither live execution nor a timing guarantee.

November 7, 2026 listed optional freeform `description` alone alongside the required objects (L91–107). December 29, 2026 retains those parameters and adds optional structured `metadata` (L91–110). The mandate error drops the UK Bacs example while retaining the scheme-dependent requirement (November L116, December L119). The request example moves from `2026-10-28.endive` to `2026-12-16.endive` and replaces concrete IDs with placeholders in both existing fields (both L14–22).

Evidence — [[raw/stripe-api-v2-money-management-inbound-transfers-create-2026-12-29|Create an Inbound Transfer, December 29]] · December 29, 2026 L7–29, L31–89, L91–110 and L112–128

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-api-v2-money-management-inbound-transfers-create-2026-12-29|December 29, 2026 · Create an Inbound Transfer]]

- [[raw/stripe-api-v2-money-management-inbound-transfers-create-2026-11-07|Create an Inbound Transfer API reference]]
