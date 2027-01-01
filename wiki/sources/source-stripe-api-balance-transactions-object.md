---
title: "Stripe — The Balance Transaction object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/balance_transactions/object"
raw_files:
  - "stripe-api-balance-transactions-object-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-provisional-credit-issuing-disputes-balance-transaction-types-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-inbound-transfers-balance-transaction-types-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-monitor-reserve-activity-on-balance-transactions-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-add-pay-with-stripe-balance-bt-types-2026-11-07.md"
  - "stripe-api-balance-transactions-object-2026-11-07.md"
tags: [stripe, balance-transactions, payouts, reconciliation, reporting, api-v1]
---

## December 29, 2026 · The Balance Transaction object

A Stripe `balance_transaction` records the net effect of a transaction on the balance identified by `balance_type`. When conversion applies, multiply the source amount in its smallest currency unit by `exchange_rate` to obtain the destination amount in its smallest unit.

`exchange_rate` is nullable. In Stripe’s JPY-to-USD example, `1000` yen × `0.64` gives `640` US cents ($6.40). The API multiplier is 100 times the whole-unit rate of `0.0064` USD per JPY.

On 2026-11-07, `exchange_rate` was nullable and the reference illustrated source-to-destination multiplication with EUR and USD cents (lines 67–68). On 2026-12-29, the same field and formula remain, but the reference explicitly specifies each currency’s smallest unit and adds the zero-decimal JPY-to-USD example (lines 67–68). This clarifies how to interpret the multiplier without establishing a runtime change.

Evidence — [[raw/stripe-api-balance-transactions-object-2026-12-29|The Balance Transaction object, December 29]] · Attributes, lines 37–56 for amounts and affected balances, 67–77 for conversion and net impact, and 85–89 for funds status and transaction type.

Related — [[stripe]] · [[stripe-balance-transactions]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 Stripe reference defines `balance_transaction` as a transaction affecting a Stripe balance. `balance_type` identifies the affected balance. The listed values are `issuing`, `payments`, `refund_and_dispute_prefunding`, and `risk_reserved` (raw lines 29–56). See [[source-stripe-api-balance-balance-object]] for aggregate balances.

- [[raw/stripe-changelog-basil-2025-05-28-add-balance-type-to-balance-transactions-2026-11-07]] — 2025-05-28.basil reference. BalanceTransaction balance_type addition and separately documented later enum.

## Amounts and availability

The gross `amount` and `fee` use the smallest currency unit. Positive gross amounts represent funds charged to another party, and negative gross amounts represent funds sent to another party. Assessed fees are positive and `fee_details` breaks them down. `net = amount - fee` gives the transaction's signed impact on the Stripe balance. Where a conversion applies, the object can report the exchange rate. The example conversion uses a EUR PaymentIntent amount and a USD Balance Transaction amount (raw lines 37–41 and 61–77).

`status` is `available` or `pending` for the transaction's net funds in the Stripe balance. `available_on` is when the net funds become available in that balance (raw lines 40–41 and 85–86).

- [[raw/stripe-changelog-2013-08-13-fee-details-moved-balance-transactions-2026-11-07]] — 2013-08-13 historical Stripe API change. Fee details have moved from charges to their corresponding balance transactions.

- [[raw/stripe-changelog-2013-08-13-fee-details-moved-balance-transactions-transfers-2026-11-07]] — 2013-08-13 historical Stripe API change. Fee details have moved from transfers to their corresponding balance transactions.

## Accounting and source objects

The nullable `source` can be expanded to the related Stripe object. The `type` enum identifies the kind of transaction. For accounting classification, Stripe points to `reporting_category`. The sample shows a transfer with a negative net amount, an expandable transfer ID as the source, and the `available` status. See raw lines 9–27 and 79–142 for the example and full enum (raw lines 79–89).

- [[source-stripe-api-topups-object]] — Top-up object and its associated balance transaction.

- [[raw/stripe-changelog-2015-08-19-balance-transactions-refunds-disputes-specify-source-2026-11-07]] — 2015-08-19 historical Stripe API note. Balance transactions with refunds or disputes now specify the corresponding ID in the source field.

- [[raw/stripe-changelog-2017-01-27-balance-transactions-no-longer-include-sourced-transfers-2026-11-07]] — 2017-01-27 historical Stripe API note. Balance transactions no longer include the sourced_transfers field.

- [[source-stripe-payouts-minimum-balance#December 2024 Acacia payout minimum balance transactions]] — 2024-12-18.acacia reference. Automatic payout minimum balance hold and release transaction types.

- [[source-stripe-refunds#March 2025 Basil partial capture and cancellation refund changes]] — 2025-03-31.basil reference. Partial capture and cancellation Refund, Charge, balance and event changes.

- [[source-stripe-data-query-transactions#November 2026 Stripe transactional data queries]] — Balance ledger SQL, transaction joins and automatic payout reconciliation scope.

### March 2025 Basil Pay with Stripe Balance transaction types

The `2025-03-31.basil` changelog applies to Connect platforms collecting subscription fees from connected accounts’ Stripe balances. A payment creates a positive platform BalanceTransaction of the existing `payment` type. On the connected account, the payment creates a **negative** `stripe_balance_payment_debit`, and a refund creates a **positive** `stripe_balance_payment_debit_reversal`. The REST change adds the two connected-account values to `BalanceTransaction.type`. (Changelog raw lines 5–24 and 64–71.)

The release gives no new platform refund type or `reporting_category` mapping. See [[stripe-balance-pay#Reporting|Pay with Stripe Balance reporting]] for the separate platform Charge and reporting-category context, and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation.

### January 2026 Clover Balance Transaction reserve activity

The January 28, 2026 Clover changelog adds `reserve_hold` and `reserve_release` to `BalanceTransaction.type`. A hold records funds entering reserve. A release records reserved funds returning to the available balance. The changelog describes filtering Balance Transaction List by these transaction types to monitor reserve activity.

The separate `BalanceTransaction.balance_type` value `risk_reserved` identifies transactions affecting the Risk Reserved balance for reconciliation. The REST change table lists the additions on the Balance Transaction object, and the upgrade instruction pins `Stripe-Version: 2026-01-28.clover`. The note leaves the transaction sign, reporting category, and any List filter by `balance_type` unspecified.

See [[stripe-reserves#Related routes|Stripe Reserves]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog Clover navigation]].

### April 2026 Dahlia inbound Transfer balance transaction types

The April 22, 2026 Dahlia changelog adds `inbound_transfer` and `inbound_transfer_reversal` to `BalanceTransaction.type`. The first identifies v2 Inbound Transfer activity, and the second identifies a reversal of that activity. Stripe describes using the values to track funding and reversed activity in the Financial Account v2 context.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The linked Inbound Transfer and Financial Account v2 references use `2026-04-22.preview`. This addition concerns the returned Balance Transaction `type`. The release leaves any `reporting_category` mapping, amount signs, timing, and which unsuccessful transfers produce a reversal unspecified. See [[source-stripe-api-v2-money-management-inbound-transfers-object#Determine current status from history|v2 Inbound Transfer status history]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### September 2026 Endive Issuing dispute provisional credit transaction types

The September 30, 2026 Endive release adds two `BalanceTransaction.type` values for Issuing disputes. `issuing_dispute_provisional_credit` records a temporary credit to the Issuing balance at dispute submission. `issuing_dispute_provisional_credit_reversal` records reversal of that temporary credit at resolution. The existing `issuing_dispute` type still records the final credit for a won dispute (changelog raw lines 9–14).

Handle both additions in readback and use either as a Balance Transactions List `type` filter. Each has a corresponding `reporting_category` for Balance Reports. The changelog leaves those category literals, eligibility for a provisional credit, exact posting timing, signs and amounts unspecified (raw lines 14–30). The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 70–77). See [[source-stripe-api-issuing-disputes-object#Evidence, status and outcomes|Issuing Dispute outcomes]] for the separate dispute lifecycle.

- [[source-stripe-issuing-purchases-disputes-provisional-credits]] — November 2026 Stripe guide — Provisional credits.

## Related Pages

- [[stripe]]
- [[stripe-payouts#Reconciliation|Payout reconciliation]]
- [[source-stripe-payouts-reconciliation]] — payout-based reconciliation flow
- [Reporting categories](https://docs.stripe.com/reports/reporting-categories.md)

## Related raw API references

- [[raw/stripe-api-balance-transactions-2026-11-07|Balance Transactions API overview]]
- [[raw/stripe-api-balance-transactions-list-2026-11-07|List Balance Transactions]]
- [[raw/stripe-api-balance-transactions-retrieve-2026-11-07|Retrieve a Balance Transaction]]

## Raw Sources

- [[raw/stripe-api-balance-transactions-object-2026-12-29|December 29, 2026 · The Balance Transaction object]]

- [[raw/stripe-changelog-endive-2026-09-30-provisional-credit-issuing-disputes-balance-transaction-types-2026-11-07|September 2026 Endive Issuing dispute provisional credit transaction types]]
- [[raw/stripe-changelog-dahlia-2026-04-22-inbound-transfers-balance-transaction-types-2026-11-07|April 2026 Dahlia inbound Transfer Balance Transaction types changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-monitor-reserve-activity-on-balance-transactions-2026-11-07|January 2026 Clover Balance Transaction reserve activity changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-add-pay-with-stripe-balance-bt-types-2026-11-07|March 2025 Basil Pay with Stripe Balance transaction types changelog]]
- [[raw/stripe-api-balance-transactions-object-2026-11-07|Balance Transaction object reference, captured 2026-11-07]]
