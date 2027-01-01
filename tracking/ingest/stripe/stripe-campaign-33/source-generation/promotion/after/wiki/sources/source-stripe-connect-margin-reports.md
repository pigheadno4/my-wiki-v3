---
title: "November 2026 Connect Margin Reports"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/margin-reports"
raw_files:
  - "stripe-connect-margin-reports-2026-11-07.md"
tags: [stripe, connect, reporting]
---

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

- [[raw/stripe-connect-margin-reports-2026-11-07|Connect margin reports]]
