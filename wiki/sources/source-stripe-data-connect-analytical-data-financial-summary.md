---
title: "November 2026 Stripe Connect Analytical Financial Summary"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/connect-analytical-data/financial-summary"
raw_files:
  - "stripe-data-connect-analytical-data-financial-summary-2026-11-07.md"
tags: [stripe, connect, financial-reporting, sigma]
---

## November 2026 Connect analytical financial summary

The November 7, 2026 [[stripe|Stripe]] guide describes `account_financial_summary_hourly` as a vertical table for the platform's connected-account relationships. It documents coverage across charge flows regardless of fee responsibility. Each row represents one hour, connected account, metric, currency and dimensional combination. Coverage starts January 1, 2024, and freshness is approximately T−1 day. Identify a measure with `category` and `metric_type`. A conditional pivot can place several metrics side by side. [Scope, grain and timing](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L5-L23) · [Vertical metric keys](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L84-L114)

### Pick the timestamp, currency and measures

Use `primary_revenue_date` for activity creation and `reported_at` for settlement. Dimensions include platform, connected account, payment method, currency and charge flow. Card funding and network apply to card transactions. The schema lists `fee_payer` as `PLATFORM` or `CONNECTED_ACCOUNT` for the relevant fee rows. `amount` uses the original currency's major unit. `amount_usd` supports comparisons after USD conversion. Separate columns carry activity counts and tax amounts. The category reference covers payments, transfers, refunds, disputes, payouts, fees, network costs and revenue share. [Dimensions and measures](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L88-L127) · [Category and metric reference](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L129-L196)

### Read the sample SQL at its printed grain and scope

- The introductory prose describes an hourly pivot for a specific connected account. The printed query truncates `primary_revenue_date` to month and groups by month, connected account and currency, with the account filter commented out. The source's hourly table grain and its sample output grain are separate. [Pivot prose and SQL](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L25-L82)
- The pivot's Stripe-fee comment says platform-billed only and says connected-account-billed rows are excluded at source. The overview describes broad charge-flow coverage regardless of fee responsibility, and the schema documents both `fee_payer` values. Keep the comment tied to the example. The capture does not resolve the fee rows available for other payer and category combinations. [Overall coverage](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L7-L11) · [Stripe-fee example](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L53-L59) · [Fee-payer dimension](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L98-L105)
- The literal `PAY_OUT` in SQL is printed as `PAY OUT` in the category reference. The same form of discrepancy appears for `APPLICATION_FEE`, `APPLICATION_FEE_REFUND`, `STRIPE_FEE` and `NETWORK_COST` when used as category values. The capture leaves the accepted SQL spelling unresolved. The chargeback example returns amount and activity count by dimensions. It supplies no denominator for a dispute rate. [Pivot category literals](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L49-L75) · [Category labels](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L146-L188) · [Chargeback example](../../raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07.md#L221-L239)

## Related Pages

- [[source-stripe-data-connect-analytical-data#November 2026 Connect analytical data overview|Connect analytical datasets]]
- [[source-stripe-data-connect-analytical-data-payments#November 2026 Connect analytical payments data|Connect transaction-level payments]]
- [[source-stripe-connect-margin-reports#Timing and in-scope activity|Connect Dashboard margin reports]]
- [[source-stripe-connect-platform-earnings-report#Dashboard and summary report|Connect platform earnings report]]

## Raw Sources

- [[raw/stripe-data-connect-analytical-data-financial-summary-2026-11-07|November 7, 2026 Stripe Connect analytical financial summary]]
