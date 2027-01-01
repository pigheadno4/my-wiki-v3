---
title: "November 2026 Create a Stripe Money Management v2 Outbound Payment"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/outbound-payments/create"
raw_files:
  - "stripe-api-v2-money-management-outbound-payments-create-2026-12-29.md"
  - "stripe-changelog-clover-2026-02-25-outbound-payments-purpose-2026-11-07.md"
  - "stripe-api-v2-money-management-outbound-payments-create-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## December 29, 2026 · Create an Outbound Payment

`POST /v2/money_management/outbound_payments` creates a Stripe Money Management v2 Outbound Payment from a Financial Account. The December reference adds two account sending-limit errors and a Dashboard confirmation requirement when `hitl_confirmation_required` is returned.

- Supply `amount`, `from` and `to`. The destination account must be configured as a recipient. Supply `recipient_verification` where recipient-name verification is mandated.
- Distinguish HTTP 400 account sending-limit errors from recipient amount and count limits. For HTTP 403 `hitl_confirmation_required`, the requester must confirm the operation in the Dashboard before execution.

November 7, 2026 listed recipient amount and count limits and approval errors (lines 142–143, 170–172, 178–185). December 29, 2026 retains those conditions and adds `outbound_payment_amount_limit_exceeded`, `transaction_limit_exceeded` and `hitl_confirmation_required` (lines 143, 171–173, 180, 184–187). The request example moves from `2026-10-28.endive` to `2026-12-16.endive` and substitutes placeholders for two test IDs. The required objects and response example remain unchanged. The descriptor wording changes from destinations to payout methods without changing the stated limits (both captures, lines 14–27, 33–85, 99–100).

Evidence — [[raw/stripe-api-v2-money-management-outbound-payments-create-2026-12-29|Create an Outbound Payment, December 29]] · Request and Response lines 11–74, Parameters lines 76–100, Returns lines 102–104, Error Codes lines 110, 120–121, 143, 171–176, 180–187.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Required request objects and destination defaults

`POST /v2/money_management/outbound_payments` creates an Outbound Payment. It requires `amount` with currency, `from` for the Financial Account and balance type, and `to` for destination details. The error table qualifies omission of a payout method: `default_payout_method_config_not_found` applies when the recipient has no default, and `currency_required` applies when destination currency and payout method are both omitted and the recipient has multiple currency default pairs. The table gives no universal fallback guarantee (raw lines 5–31, 76–85, 120–121).

Optional fields include description, metadata, recipient notifications and statement descriptor. The descriptor must contain 3–22 characters for most destinations, has a stated 500-character allowance for Financial Account destinations, and cannot contain profanity (raw lines 87–100).

- [[source-stripe-api-changelog#April 2025 Global Payouts preview launch]] — 2025-04-30.preview reference. Dated US and UK Global Payouts launch and Money Management v2 operation map.

- [[source-stripe-api-changelog#July 2025 Money Management v2 financial address requirement preview]] — 2025-07-30.preview reference. Outbound payment and transfer financial_address_creation_required error and remediation scope.

- [[source-stripe-api-changelog#December 2025 Money Management v2 cross-border payout preview]] — 2025-12-15.preview reference. Dated recipient-country expansion and exact money movement resource scope.

- [[source-stripe-api-v2-core-accounts-object#February 2026 preview Global Payouts recipient expansion]] — 2026-02-25.preview reference. Dated February recipient-country expansion and readback scope.

- [[source-stripe-api-v2-core-accounts-object#March 2026 preview Global Payouts recipient expansion]] — 2026-03-25.preview reference. Dated March recipient-country expansion and readback scope.

- [[source-stripe-api-v2-core-accounts-object#April 2026 preview Global Payouts recipient expansion]] — 2026-04-22.preview reference. Dated recipient expansion and Japan bank-account enum compatibility.

- [[source-stripe-global-payouts-send-money-link#November 2026 Stripe Global Payouts to Link]] — Link payout preview, recipient capability and grant scope.

- [[source-stripe-global-payouts-send-money-paper-checks#November 2026 Global Payouts paper checks]] — Paper check setup, preview payout scope and file attachment qualification.

### February 2026 preview Outbound Payment purpose

The February 25, 2026 preview adds optional `purpose` to Money Management v2 Outbound Payment Create and the returned Outbound Payment object. For US ACH payroll payments, the release says an integration can set `purpose=payroll` to help address upcoming NACHA requirements. The changelog leaves other values, validation failures and the exact compliance requirements unspecified (changelog raw lines 9–21).

The direct REST upgrade specifies `Stripe-Version: 2026-02-25.preview`. See the [[source-stripe-api-v2-money-management-outbound-payments-object#Arrival, verification and status fields|Outbound Payment object readback]] and [[stripe-money-management-v2#Outbound Payments|Money Management v2 outbound routes]] (changelog raw lines 67–74).

## Verification, quotes and approval

Supply a RecipientVerification ID where recipient-name verification is mandated. Separate rows cover a missing, consumed, unacknowledged, expired, unknown, mismatched or outdated verification. When a cross-border payment requires fee and amount estimates before initiation, the table includes a missing-quote error. It also lists quote expiry and mismatch on `from`, `to`, `amount` or `delivery_options`. A distinct error describes an outbound payment requiring upfront fee and FX disclosure where a Payout Intent with an FX Quote is available to review them before payment confirmation (raw lines 96–97, 130, 153–162, 187).

- [[source-stripe-global-payouts-send-money#November 2026 sending Stripe Global Payouts]] — The dated UK Confirmation of Payee flow describes latest-result selection when the ID is omitted and scoped reuse. The two captures leave the overlap unresolved.

The destination Account must be configured as a recipient (`account_not_configured_as_recipient`, raw line 110). Separate errors address inactive recipient capabilities or features (raw lines 171, 174–175). The error table also covers source balance and insufficient funds, inactive or restricted account capabilities, incompatible delivery or payout methods, mutually exclusive `delivery_options` and `payout_method_options`, approval required or blocked (403), approval-request conflict (409) and two distinct 409 idempotency outcomes for a resource conflict or changed retry parameters (raw lines 106–192).

- [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration]] — June 2025 preview Outbound Payment Create error-code changes and their operation scope.

## Endive example

The `2026-10-28.endive` request uses a USD Financial Account source and a bank payout method for the recipient. The non-live example returns an Outbound Payment with `status=processing`, `cancelable=true` and an expected arrival date. It leaves actual arrival and availability in a particular market unverified (raw lines 11–74, 102–104).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-api-v2-money-management-outbound-payments-object]]
- [[source-stripe-api-v2-money-management-outbound-payments-cancel]]
- [[stripe-treasury-money-movement#Outbound Payments]]
- [[source-stripe-account-approvals#Rule and reviewer scope|Two-Party Approvals and agent-tagged payout actions]] for the separately documented governance workflow.
- [[source-stripe-api-treasury-outbound-payments-create]] for v1 Create.

## Raw Sources

- [[raw/stripe-api-v2-money-management-outbound-payments-create-2026-12-29|December 29, 2026 · Create an Outbound Payment]]

- [[raw/stripe-changelog-clover-2026-02-25-outbound-payments-purpose-2026-11-07|February 25, 2026 preview Outbound Payment purpose changelog]]
- [[raw/stripe-api-v2-money-management-outbound-payments-create-2026-11-07|Create an Outbound Payment API reference]]
