---
title: "Connect Settlement Reserves"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/risk-management/settlement-reserves"
raw_files:
  - "stripe-connect-risk-management-settlement-reserves-2026-12-29.md"
  - "stripe-connect-risk-management-settlement-reserves-2026-11-07.md"
tags: [stripe, connect, reserves, settlement, balance-transactions]
---

## December 29, 2026 · Settlement reserves

Stripe’s Connect guide now specifies `reserve_read` and `balance_read` for restricted keys used to review settlement reserves. Use the Reserves API to identify active plans and reconcile their holds and releases against the payments and settlement reserve balances.

- List plans with `status=active` and `destination=settlement_reserved`. The request examples use `2026-09-30.preview`. Funds in `settlement_reserved.available` remain unavailable for payouts or other outbound movements.
- Disabling a plan stops new holds. Reconcile `plan_disabled` releases by plan because they can cover multiple holds and process asynchronously. Released funds retain their original availability date.

On November 7, 2026, Stripe listed `reserve_plan_read`, `reserve_hold_read`, `reserve_release_read`, `balance_amount_read` and `balance_read` for restricted keys. On December 29, 2026, it listed `reserve_read` and `balance_read` instead (both captures, line 19). The plan filters, preview request version and release reconciliation instructions stayed the same (both captures, lines 23–30 and 160–162). Example identifiers and curl quoting changed without a documented change to those operations (both captures, lines 37, 105–122, 139–153 and 183–206).

Evidence — [[raw/stripe-connect-risk-management-settlement-reserves-2026-12-29|Settlement reserves, December 29]] · Retrieve settlement reserves, lines 15–30, 93–95 and 160–162. Reconcile balance transactions, lines 164–175 and 214–224.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect settlement reserves

In this November 7, 2026 [[stripe|Stripe]] guide, a [[stripe-reserves#Reserve Plan|settlement reserve]] moves existing pending funds and incoming payment proceeds into a separate balance. Funds already available remain usable subject to other restrictions. Released proceeds keep their original availability date. Funds in `settlement_reserved.available` have settled but still cannot fund payouts or other outbound movements. Use the Reserve Plan status to determine activity, since a nonzero reserved balance can persist while releases process. [Raw lines 5–19](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L5-L19) and [53–95.](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L53-L95)

### Identify plans, holds and releases

The request fixtures use `2026-09-30.preview`. Restricted keys need `reserve_plan_read`, `reserve_hold_read`, `reserve_release_read`, `balance_amount_read` and `balance_read` for these requests. List plans with `status=active` and `destination=settlement_reserved`. Inspect holds and releases by plan. Match a hold’s `source_charge` to the original payment so reserve activity does not count as a second payment. [Raw lines 15–30](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L15-L30) and [97–133.](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L97-L133)

A `plan_disabled` release can aggregate more than one hold. Disabling stops new holds and processing releases is asynchronous. Reconcile across the plan to confirm all proceeds have returned. To associate the release with individual holds, match each hold’s `release_details.reserve_release` to the release ID or filter release listing by `reserve_hold`. The hold filter can include reversals from refunds or disputes. [Raw lines 131–162.](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L131-L162)

### Reconcile the two balances

| Movement | Balance transaction on `payments` | Balance transaction on `settlement_reserved` |
| --- | --- | --- |
| Hold | Debit `reserved_funds` | Credit `reserve_hold` |
| Release | Credit `reserved_funds` | Debit `reserve_release` |

Filter Balance Transactions by supported `type` or `source`, then inspect returned `balance_type` and `status`. `balance_type` is unavailable as a list request filter. Both sides share a `reshold_` or `resrel_` source, respectively. Released funds return as pending before their original settlement date and available afterward. Reserve-side status `available` still identifies reserved funds. If both risk and settlement reserves apply to the payment, deduct the risk-reserve share first and reconcile the two holds separately. [Raw lines 164–224.](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L164-L224)

### Subscribe to reserve events

Set the event destination to API version `2026-09-30.preview` or later independently of the REST request header, and verify webhook signatures. For `reserve.plan.created` and `reserve.hold.created`, check `destination`. `reserve.plan.disabled` marks the plan inactive while releases may still be processing. Reconcile `reserve.release.created` by plan for bulk disable releases or by hold for charge-linked releases, then refresh the balance. Use `balance.available` for availability and `account.updated` independently for account requirements. Neither `balance.available` nor `payouts_enabled` establishes individual reserve activity. The guide supplies no exact processing latency or general eligibility result. [Raw lines 226–239.](../../raw/stripe-connect-risk-management-settlement-reserves-2026-11-07.md#L226-L239)

## Related Pages

- [[stripe-reserves#Reserve Plan|Reserve Plan and related resource types]]
- [[source-stripe-api-reserve-plan-object#September 2026 Endive settlement reserves|September 2026 Endive settlement-reserve change]]
- [[source-stripe-connect-connected-account-reserves#Holds, releases and balance transactions|Connected-account risk reserves and ledger]]
- [[source-stripe-api-balance-transactions-object#January 2026 Clover Balance Transaction reserve activity|Separately versioned Balance Transaction reserve activity]]

## Raw Sources

- [[raw/stripe-connect-risk-management-settlement-reserves-2026-12-29|December 29, 2026 · Settlement reserves]]

- [[raw/stripe-connect-risk-management-settlement-reserves-2026-11-07|November 7, 2026 Connect settlement reserve guide]]
