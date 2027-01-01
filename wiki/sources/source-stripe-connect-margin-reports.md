---
title: "November 2026 Connect Margin Reports"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/margin-reports"
raw_files:
  - "stripe-connect-margin-reports-2026-12-29.md"
  - "stripe-connect-margin-reports-2026-11-07.md"
tags: [stripe, connect, reporting]
---

## December 29, 2026 · Connect margin reports

Stripe documents how platforms calculate monthly Connect margins for activity where they control pricing and bear the fees. The December guide clarifies destination charge and Account Debit coverage, transfer reversal direction and refund fee accounting.

- In the live Dashboard, select a month and download the desired report seven days after month-end. The listed roles are Administrator, Analyst, Data Migration Specialist, Developer, Tax Analyst and View only. Sandboxes are excluded.
- Use Summary for platform margin, Connected Account for account profitability and Transaction for individual charges. Add revenue and signed fees to calculate margin. Transaction omits non-transactional revenue and fees, so aggregate totals are normally higher. Deleted or disconnected accounts are excluded from Connected Account, and disconnection can affect Summary.
- Stripe attributes charges to the originating event month. The report normalizes all values to USD using the exchange rate at the time of each activity. Network costs can change for up to two months after the transaction.

On November 7, 2026, the support list and tables covered transfer earnings and Account Debits, but the data section limited support to explicit application fees (lines 13–17, 54–61, 102–106, 145–149). On December 29, 2026, that restriction is removed. The guide explicitly includes destination charges using `transfer_data[amount]` and Account Debits in Summary and Connected Account (lines 54–61). The Transaction table now describes `transfer_reversal_amount` as moving funds from the connected account back to the platform, previously described as going back to the connected account. It defines `stripe_refund_fees_subtotal_amount` and `stripe_refund_fees_tax_amount` as refund fees excluding tax and their tax, previously described as refunded processing fees and their tax (November 7, lines 209–220, December 29, lines 205–214). Both captures retain the same report choices, access rules and adjustment window (lines 19–50 in each).

Evidence — [[raw/stripe-connect-margin-reports-2026-12-29|Connect margin reports, December 29]] · December 29, 2026, Margin report data, lines 52–72. See report selection and exclusions at lines 76–82, 114–120 and 175–181, and Transaction revenue and cost fields at lines 203–214.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect Margin Reports

[[stripe|Stripe]] Connect Margin Reports cover volume, revenue and fees where the platform is responsible for pricing and fees. Download Summary, Connected Account or Transaction reports by month in the live Dashboard. The selected month's reports are available seven days after month-end. The listed roles are Administrator, Analyst, Data Migration Specialist, Developer, Tax Analyst and View only.

- [[source-stripe-connect-dashboard-grow-your-connect-business#November 2026 Connect Platform Growth Studio]] — Dated Connect Dashboard growth recommendations and platform tools.

### Timing and in-scope activity

Charges use the originating event timestamp for reporting month. For example, a fee assessed February 1 for a January 31 charge appears in January. Values normalize to USD using the rate at each activity, such as capture, dispute creation or fee creation. Network costs can change up to two months after the transaction.

The charge data discussion includes Connect direct charges and destination charges for which the platform collects application fees, with or without `on_behalf_of` for destination charges. It also includes application fees and Stripe fees for Instant Payouts. It excludes failed charges, separate charges and transfers, platform-account direct charges, and connected-account direct charges when that account pays the fees, initiates the charge or is no longer connected when the report is generated.

The general platform-support list includes explicit application fees, `transfer_data[amount]` and Account Debits. The later margin-data text limits its description to explicit application fees, while the report tables still list transfer earnings and account debit fields where applicable. The capture does not resolve the relationship between the platform-support list and the later charge inclusion statement.

- [[source-stripe-connect-platform-earnings-report#November 2026 Connect platform earnings report]] — Platform earnings report, report-period scope and treatment of disconnected accounts.

- [[source-stripe-data-connect-analytical-data#November 2026 Connect analytical data overview]] — Connect analytical data overview and exact Financial Summary, Merchants and Payments routes.

- [[source-stripe-data-connect-analytical-data-financial-summary#November 2026 Connect analytical financial summary]] — Connect analytical financial-summary rows, amounts and reporting boundaries.

### Pick the reporting level

| Report | Scope |
| --- | --- |
| Summary | Monthly platform volume, revenue and fees, including activity such as non-transactional network costs. Disconnecting an account can change values. |
| Connected Account | Monthly volume, revenue and fees by connected account. Deleted or disconnected accounts are excluded. |
| Transaction | Individual transaction entries. Excludes non-transactional fees and revenue and should not be used to determine total connected-account profitability. |

The Transaction report can omit out-of-band fees such as Card Account Updater and non-transactional scheme fees, so the aggregate reports generally have larger totals than a sum of transaction rows. Fees appear as negative numbers in the Connected Account and Transaction reports, so margin adds revenue and fees. The Summary uses net revenue plus net fees. The capture gives no example of actual platform access or reconciliation and supplies no Reporting API report type ID.

- [[source-stripe-data-connect-analytical-data-payments#November 2026 Connect analytical payments data]] — Connect analytical payments schemas and reporting boundaries.

## Related Pages

- [[stripe-financial-reporting#Report Types]]
- [[source-stripe-connect-charges#November 2026 Connect charge types]]
- [[source-stripe-connect-instant-payouts#November 2026 Connect Instant Payouts]]

## Raw Sources

- [[raw/stripe-connect-margin-reports-2026-12-29|December 29, 2026 · Connect margin reports]]

- [[raw/stripe-connect-margin-reports-2026-11-07|Connect margin reports]]
