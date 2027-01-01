---
title: "Adyen accounts receivable balance positions"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/closing-your-fiscal-period/account-receivable-position-dashboard"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/closing-your-fiscal-period/account-receivable-position-dashboard/2026-12-27.md"
  - "adyen/docs/reporting/closing-your-fiscal-period/account-receivable-position-dashboard/2026-09-15.md"
tags: [adyen, reporting, accounts-receivable, fiscal-close, reconciliation]
---

## Overview

The December 27, 2026 guide covers the Customer Area Accounts receivable dashboard for Company or Merchant accounts. Total receivable covers captured amounts awaiting payout. For Adyen for Platforms, only platform or marketplace revenue counts. Funds allocated to users are excluded (lines 19–21, 85–88).

## Key takeaways

Viewing the overview and downloading its report require an online payments integration or a Terminal API integration with payment terminals and the Merchant Financial Customer Area role. Both features are unavailable if you process transactions in India (lines 29–33).

On first access, select the account, time zone and monthly schedule under Reconciliation > Accounts receivable. Calendar month-end overviews are ready on the following month’s first day until cancellation or change. Custom schedules run through the dates entered. After scheduling, you can request a past date and time zone. Generation may take time (lines 37–79).

For accounts transacting in multiple currencies, Adyen converts and sums applicable transactions or splits in the Company invoice currency or Merchant primary settlement currency. Total balance adds reserve and deposit to total receivable (lines 85–104).

Adyen generates the transaction report with the overview. Apply an available date and download the CSV from the dashboard. Adyen sends no report-ready webhook and provides no SFTP delivery. All columns are enabled by default and remain configurable (lines 108–123).

> [!warning] Contradiction
> Conflict over transaction report defaults. On 2026-09-15, some columns were disabled by default, explicitly including Installment Reference and Booking Date (lines 117–122, 132, 137). On 2026-12-27, all columns are enabled by default and users can still change their selection and order (lines 118–123, 133, 138). The December structure adds Value Date, Transfer ID, Description and BalancePlatform (2026-09-15 lines 130–145, 2026-12-27 lines 131–150). The wiki finds that the December example still omits all four headers (line 160). Neither example establishes the default export layout. Both structures list RefundReserve while the examples show Reserve and separate Deposit rows (2026-09-15 lines 133–136, 155–178, 2026-12-27 lines 134–137, 160–183). The guides do not establish that the two reserve labels are interchangeable or that every row represents an unpaid capture.
>
> September described captured, unpaid transactions without specifying platform allocations (2026-09-15 lines 19, 85–90, 107). December explicitly limits the Adyen for Platforms position to platform or marketplace revenue, excludes user allocations and covers applicable splits in multicurrency conversion and transaction reporting (2026-12-27 lines 21, 86–91, 108). This clarification does not establish whether or when processing changed.
>
> The 2026-10-16 wiki summary narrowed the India restriction to individual transactions processed in India and presented end-of-March 2026 availability for Advancements as established. The September guide said the overview and transaction report were unavailable if you process transactions in India and described Advancements availability prospectively (2026-09-15 lines 31–32). December retains the same India condition and omits the Advancements statement (2026-12-27 lines 29–33). Neither capture confirms an Advancements rollout or withdrawal.
>
> Both guides retain the integration and role requirements, historical generation after July 1, 2025, scheduling before manual generation and dashboard CSV download without webhook notification or SFTP delivery (2026-09-15 lines 27–30, 36–78, 107–115, 2026-12-27 lines 29–32, 37–79, 108–116). Both describe automatic capture immediately after authorization of the payment request as the default. Some payment methods allow capture separately from authorization (2026-09-15 line 133, 2026-12-27 line 134).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide describes the Customer Area **Accounts receivable** dashboard for viewing open balance positions at selected Company or Merchant account scope and downloading a transaction CSV for fiscal-period reconciliation. It is reporting evidence for an account and selected date, not proof of bank receipt, final settlement, completed reconciliation, accounting treatment, merchant-of-record identity, or legal ownership of funds. See [[adyen]] and [[adyen-reporting]].

### Key takeaways · 2026-09-15

- **Access and availability:** The guide requires an online payments or Terminal API integration and the **Merchant Financial** Customer Area role to view the overview and download its report. It states that historical position views can be generated anytime after July 1, 2025; this does not specify the earliest historical position date; for Advancements processing the overview and report become available at the end of March 2026; and they are unavailable for transactions processed in India. These are dated guide claims, not a current entitlement check for a particular account.
- **Generation and time scope:** On first access, the user sets a monthly generation schedule for the selected Company or Merchant account. Calendar-month schedules produce an overview ready on the following month's first day; custom schedules use entered fiscal end dates and stop after the last entered date until more dates are added. After scheduling, users can generate additional historical dates with a selected time zone; generation may take time. The selected account, date, and time zone are essential to interpreting a position.
- **Position identities:** **Total receivable** is described as captured transactions not yet paid out, converted to the account's base currency when multiple currencies are involved. The Company base currency is its invoice currency; the Merchant base currency is its primary settlement currency. **Total balance** is the sum of total receivable, reserve, and deposit. The guide describes reserve as money added by the merchant to cover operational expenses when in-process funds are insufficient, and deposit as an Adyen-held amount for potential payment-processing liabilities; an account may have no deposit. These are distinct position categories, not interchangeable payout or bank-balance amounts.
- **Transaction report:** Generating an overview also generates a CSV for transactions making up the account's total receivable, downloaded from the dashboard for a selected overview date. The page explicitly says Adyen does not send this report via the usual report-ready webhook or configured SFTP delivery. Some columns are disabled by default and users may configure their selection/order. The structure also describes balance types `Capture`, `Deposit`, `Payable`, and `RefundReserve`; the example includes reserve rows. Read report rows and the exact balance type rather than assuming every sample row is an unpaid captured payment.
- **Evidence limits:** `Payable` is described as available for a next payout batch to close that date; this is not a bank-arrival or final payout claim. Reported positions and example CSV values should be reconciled against the merchant's own records and other applicable financial evidence before drawing an accounting conclusion.

### Detail locators · 2026-09-15

- `## Requirements`, lines 21–32: integration, role, historical-generation availability, Advancements and India limits.
- `## How it works` and `## Generate overviews`, lines 34–78: first-use schedule, monthly/custom dates, manual historical generation, account selection and time zone.
- `## Accounts receivable overview`, lines 80–103: receivable, total balance, reserve, deposit and base-currency definitions.
- `## Download a transaction report`, lines 105–122: CSV retrieval, absence of webhook/SFTP delivery, optional columns.
- `## Report structure`, lines 124–145: row fields, balance types, transaction/base currency and amounts; `## Report example`, lines 151–178: illustrative rows only.

### Related · 2026-09-15

- [[adyen-reporting]] — reporting concept and reciprocal source route.
- [[adyen-account-structure]] — distinct Company and Merchant account scopes.

## Raw Sources

- [[raw/adyen/docs/reporting/closing-your-fiscal-period/account-receivable-position-dashboard/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/closing-your-fiscal-period/account-receivable-position-dashboard/2026-09-15|Accounts receivable balance positions, captured 2026-09-15]]
