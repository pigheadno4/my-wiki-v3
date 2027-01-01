---
title: "Connect platform earnings report"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-earnings-report"
raw_files:
  - "stripe-connect-platform-earnings-report-2026-11-07.md"
tags: [stripe, connect, financial-reporting, platform-earnings]
---

## November 2026 Connect platform earnings report

The November 7, 2026 [[stripe|Stripe]] guide describes a monthly Connect Dashboard report across connected-account fee payers and pricing plans. It includes charge, refund and dispute volume, application fees, net earnings from transfers, account debits, Stripe revenue share and fees billed to the platform. Separate charges and transfers are in scope. The connected-account report includes activity during the report period for accounts that may now be deleted or disconnected. The guide leaves transaction timing relative to those changes unstated. It excludes platform-level charges unrelated to connected accounts and failed-charge volume, while including failed-charge fees. See [coverage and exclusions](../../raw/stripe-connect-platform-earnings-report-2026-11-07.md#L9-L28) and [connected-account scope](../../raw/stripe-connect-platform-earnings-report-2026-11-07.md#L76-L92).

### Dashboard and summary report

Access is live-mode Dashboard only. The monthly report is available seven days after month-end to Administrator, Analyst, Data Migration Specialist, Developer, Tax Analyst and View only roles. The summary groups by category, `fees_payer`, month, description and currency, and includes subtotal, tax, total and count. Volume rows cover `application` and `account`. Network fees appear only in `application` rows. `account` includes Stripe revenue-share rows and `unknown` usually reflects delayed fees. These report classifications do not establish the actual billing configuration of every charge. See [summary fields and payer values](../../raw/stripe-connect-platform-earnings-report-2026-11-07.md#L30-L74).

- [[source-stripe-data-connect-analytical-data#November 2026 Connect analytical data overview]] — Connect analytical data overview and exact Financial Summary, Merchants and Payments routes.

- [[source-stripe-data-connect-analytical-data-financial-summary#November 2026 Connect analytical financial summary]] — Connect analytical financial-summary rows, amounts and reporting boundaries.

### Connected-account report and revisions

Choose the output currency and select the columns offered for the platform. Fee columns include Stripe and network fees billed to the platform, excluding fees directly billed to connected accounts. For monetization via `transfer_data[amount]`, transfer earnings are the charge amount less that field. `net_margin` adds the negative `net_fees` value to `net_revenue`. `net_margin_bps` uses `net_margin/amount` in basis points and is zero when `amount` is zero. See [connected-account columns](../../raw/stripe-connect-platform-earnings-report-2026-11-07.md#L90-L147).

The originating charge timestamp determines the charge’s report month even if a related fee is assessed later. Network costs can change for up to two months after a transaction, and the report returns the most current figures available when opened. The guide describes the earnings report as broader than pricing-filtered Margin Reports and mentions FX and settlement dates without defining an FX algorithm. It provides no Reporting API report type ID or observed report result. See [attribution and revisions](../../raw/stripe-connect-platform-earnings-report-2026-11-07.md#L149-L161).

## Related Pages

- [[source-stripe-connect-margin-reports#Timing and in-scope activity|Connect Margin Reports timing and scope]]
- [[stripe-financial-reporting#Report Types|Stripe report types]]

## Raw Sources

- [[raw/stripe-connect-platform-earnings-report-2026-11-07|Platform earnings report (2026-11-07)]]
