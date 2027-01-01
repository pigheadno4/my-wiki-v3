---
title: "November 2026 Stripe Connect Analytical Payments Data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/connect-analytical-data/payments"
raw_files:
  - "stripe-data-connect-analytical-data-payments-2026-11-07.md"
tags: [stripe, connect, payments, financial-reporting]
---

## November 2026 Connect analytical payments data

The November 7, 2026 [[stripe|Stripe]] guide describes `connect_payments` as a wide current-cumulative-state table across Connect charge flows, account types and fee-payer configurations. The grain is one row per `charge_id` and settlement `currency`. Coverage begins January 2024, with daily cadence and approximately T−3 days freshness. Amounts for multiple captures are combined in the charge row. When separate charges and transfers involve several connected accounts, `connected_account_merchant_id` identifies the first. Standalone charges made by connected accounts appear as a single row. [Scope and timing](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L5-L22) · [Cumulative and attribution behavior](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L55-L68)

### Read signed amounts and allocation fields

Base settlement `amount` is in major units and can differ from the original charge amount for a cross-currency charge. Refunds, disputes, reversals and fees are negative. The schema separates cumulative transfer, refund, dispute and reversal amounts from revenue, network costs and Stripe fees. It lists denomination fields and converted USD amounts where available. The proportional fee columns allocate some non-transaction platform fees by global, country and payment-method scope. `margin_amount` has its own `margin_currency` and a separate `margin_amount_usd`. [Settlement units and identity](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L55-L92) · [Activity and revenue fields](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L94-L147) · [Costs and Stripe fees](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L149-L257) · [Fee allocations and margin](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L259-L289)

### Aggregate and compare within the platform

- The payment-method sample aliases `COUNT(*)` as `charge_count`. It counts charge-currency rows, so a charge represented in multiple currencies can contribute multiple rows. The sample sums `amount` and `margin_amount` without a currency grouping or normalization. Preserve the corresponding currency for each unconverted measure or use the documented USD fields for cross-currency comparison. [Row grain](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L15-L22) · [Base and USD measures](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L86-L92) · [Margin fields and sample](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L278-L315)
- The reconciliation example aggregates by connected account, country, charge creation month and currency. To compare with the financial summary, its prose directs a join within the current platform using `connected_account_merchant_id`, activity month and currency, because the payments schema lacks `platform_merchant_id`. Platform activity that cannot be attributed to a payment can cause totals to differ. [Reconciliation scope and sample](../../raw/stripe-data-connect-analytical-data-payments-2026-11-07.md#L317-L337)

## Related Pages

- [[source-stripe-data-connect-analytical-data#November 2026 Connect analytical data overview|Connect analytical datasets]]
- [[source-stripe-data-connect-analytical-data-financial-summary#November 2026 Connect analytical financial summary|Connect analytical financial summary]]
- [[source-stripe-data-connect-analytical-data-merchants#November 2026 Connect analytical merchants data|Connect analytical merchants]]
- [[source-stripe-connect-margin-reports#Pick the reporting level|Dashboard Margin Reports and reporting levels]]
- [[stripe-financial-reporting#Report Types|Stripe financial report types]]

## Raw Sources

- [[raw/stripe-data-connect-analytical-data-payments-2026-11-07|November 7, 2026 Stripe Connect analytical payments data]]
