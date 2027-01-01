---
title: "Capital reporting and reconciliation | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/reporting-and-reconciliation"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/reporting-and-reconciliation/2026-12-27.md"
  - "adyen/docs/capital/reporting-and-reconciliation/2026-09-15.md"
tags: [adyen, capital, platforms, repayments, reconciliation, reports, webhooks]
---

## Overview

The 2026-12-27 Adyen Capital guide covers business loan repayment and merchant cash advance fulfillment through balance platform webhooks and reports. Both use transfer type repayment. Platforms must relabel advance bookings in user-facing statements, payout reports and transaction histories. They must never show them as loan repayments. Daily earnings deduction is an example (lines 17–28).

## Key takeaways

A Capital-enabled Adyen for Platforms integration is required. Report operations require the applicable Customer Area roles. Webhook reconciliation requires both Transfer and Transaction subscriptions (lines 30–43).

For users with an active loan or advance, Adyen automatically withholds a fixed percentage of net captured volume. Deductions follow daily settlement regardless of payout cadence and normally book about an hour after sales-day close. Schedule payouts at least an hour after close because earlier payouts can miss the booking. Adjustments can change amounts, and settlement-delay changes during the sales day split deductions (lines 44–66).

Automatic deductions create one outgoing repayment. Manual transfers bypass withholding and create an incoming capitalFundsCollection followed by an outgoing repayment. Retrieve and share each new disbursement’s dedicated bank details without reusing earlier details (lines 50, 68–72).

Confirm bookings through balancePlatform.transaction.created or reconcile report identifiers and proportional principal or advance and fee amounts. Check grant balances and status separately for completion (lines 74–146, 170–191).

> [!info] Documentation changes
> The 2026-09-15 guide described repayments and disbursements, scheduled and unscheduled repayments, and loan principal and fees (lines 17–24, 46–48, 64–68, 114–131). The 2026-12-27 guide explicitly includes merchant cash advance fulfillment under the same repayment transfer type and prohibits displaying advance bookings as loan repayments. It describes automatic daily deductions and manual transfers and clarifies that manual transfers bypass captured-volume withholding (lines 17–28, 50–52, 68–72). Capital Principal Amount now explicitly covers advance amounts as well as loan principal, and the guide directs platforms to reconcile against grant records. The worked example now specifies a business loan while retaining the same calculation and dates (2026-09-15 lines 116–131, 144–164 and 2026-12-27 lines 120–135, 148–168). Both captures retain the near-close payout exception, one-transfer and two-transfer patterns, disbursement-specific bank details, transaction-webhook booking confirmation and zero-total plus Repaid completion test (2026-09-15 lines 40–48, 66–68, 85–91, 166–173 and 2026-12-27 lines 44–52, 70–72, 89–95, 170–177). December explicitly applies the completion test to advances as well. The revision establishes neither a product launch date nor a change in transfer mechanics.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Capital guide describes how a Capital-enabled Adyen for Platforms integration can reconcile booked disbursements and repayments using balance-platform Transfer/Transaction webhooks or Balance Platform Accounting and Payout Reports. It explains the repayment's sales-date alignment, report identifiers and principal/fee split. See [[adyen-capital]]; [[adyen-reporting]] covers the wider report evidence boundary.

### Key takeaways · 2026-09-15

- A Capital-supporting Platforms integration is required. To configure Accounting Report columns, the guide lists Merchant admin, Merchant report, Merchant financial or Merchant POS Report roles; report generation/download require the respective Generate and Download Balance Platform reports roles. Webhook reconciliation requires subscribing to both Transfer and Transaction webhooks. These are guide prerequisites, not proof a particular account has Capital capability or report access. [Raw: lines 26–40]
- For a user with an active grant, Adyen reserves a fixed percentage of net captured volume and books repayment approximately one hour after sales-day close, before payout, aligned to the sales date. It processes repayments daily as funds settle, independent of payout cadence. A payout scheduled at or near close may precede the repayment, leaving it out of that payout report; the guide advises at least an hour's gap. Over-reservation can be released at booking, while pre-close chargebacks and refunds may adjust reserved funds; a post-booking chargeback does not adjust that repayment, and a refund may arrive too late for the day's booking. A settlement-delay change during the sales day can yield two repayment bookings. [Raw: lines 38–62]
- A scheduled repayment has one outgoing `repayment` transfer. An unscheduled repayment has an incoming `capitalFundsCollection` transfer followed by an outgoing `repayment` transfer, both on the user's balance account; reconcile both lines. The page says each new disbursement has dedicated bank-account details for unscheduled repayment, which must not be reused from an earlier disbursement. [Raw: lines 64–68]
- In Transfer webhooks, identify a repayment by `category=grants`, `type=repayment`, outgoing direction, and grant-ID `reference`; `received` and `authorized` precede `booked`. Match `transfer.id` in a `balancePlatform.transaction.created` webhook to confirm balance-account booking; for the outgoing repayment, the transfer reference matches the related grant ID. The guide recommends triggering completed-repayment reconciliation from the transaction webhook, not a timer. [Raw: lines 70–93]
- In the Balance Platform Accounting Report, use `Category=grants`, the relevant `Type` and `Booking Date`; verify sales-date alignment through `Value Date`. Match `Transfer Id`, `Transaction Id` and `Reference` to webhooks or other reports. Add `Capital Principal Amount` and `Capital Fee Amount` columns to see the proportional principal/fee split for each repayment. The Payout Report groups repayment transfer lines with related sales and payouts by payout date; its `grants/repayment` rows use Transfer Id and Reference. Webhook amounts use minor units, report amounts payment currency, and outgoing repayment amounts appear negative in reports. [Raw: lines 95–143, 177–187]
- Report and webhook rows are individual repayment bookings. The page directs readers to `GET /grants/{grantId}` or a Capital grant webhook for outstanding principal, fee, total and status; its documented fully repaid condition is total zero **and** status `Repaid`. The worked USD 77.20 example and a `bankTransfer` payout row do not establish any actual user's debt, completed financing, or beneficiary bank receipt. [Raw: lines 144–175]

### Detail locators · 2026-09-15

- Integration, roles, webhook subscriptions and payout-timing limitation: raw lines 26–40.
- Repayment timing, reservation adjustments, settlement-delay split and scheduled/unscheduled transfers: raw lines 42–68.
- Transfer/Transaction webhook identity, statuses and booking confirmation: raw lines 70–93.
- Accounting and Payout Report grains, principal/fee columns and joins: raw lines 95–143.
- Illustrated dates/signs, outstanding-grant check and cross-report identifiers/units: raw lines 144–187.

### Related · 2026-09-15

- [[adyen-capital]] — Capital product and grant lifecycle context
- [[adyen-reporting]] — provider reporting evidence boundary
- [[adyen-platforms]] — balance-platform context
- [Repayment](https://docs.adyen.com/capital/repayment) — related Capital lifecycle guide
- [Get grant details](https://docs.adyen.com/capital/get-grant-balances) — linked outstanding-balance guide
- [Capital webhook types](https://docs.adyen.com/capital/webhook-types) — linked webhook structures

## Raw Sources

- [[raw/adyen/docs/capital/reporting-and-reconciliation/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/reporting-and-reconciliation/2026-09-15|Adyen Capital reporting and reconciliation — collected 2026-09-15]]
