---
title: "November 2026 Stripe Connect Analytical Data Overview"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/connect-analytical-data"
raw_files:
  - "stripe-data-connect-analytical-data-2026-11-07.md"
tags: [stripe, connect, analytics, data-pipeline]
---

## November 2026 Connect analytical data overview

The November 7, 2026 [[stripe|Stripe]] guide describes a curated data layer for Connect platforms using Sigma or Data Pipeline. It covers payment activity, revenue and fees across the platform's connected accounts, including destination charges, on-behalf-of charges, facilitated direct charges, and separate charges and transfers. The guide describes coverage beyond the standard Connect reporting tables and presents consistency with Dashboard and Connect Insights figures as a product goal. This overview does not specify a reconciliation method or cross-surface comparison. [Layer and charge-flow scope](../../raw/stripe-data-connect-analytical-data-2026-11-07.md#L5-L11) · [Availability](../../raw/stripe-data-connect-analytical-data-2026-11-07.md#L33-L35)

### Choose a dataset

| Dataset | Use this source to find |
| --- | --- |
| [[source-stripe-data-connect-analytical-data-financial-summary#November 2026 Connect analytical financial summary|Financial summary]] | `account_financial_summary_hourly` for aggregated volume, revenue, fees, chargebacks and payouts. |
| [[source-stripe-data-connect-analytical-data-merchants#November 2026 Connect analytical merchants data|Connect merchants]] | `connect_merchants` for onboarding milestones, activation dates, behavior settings and connection status. |
| [[source-stripe-data-connect-analytical-data-payments#November 2026 Connect analytical payments data|Connect payments]] | `connect_payments` for individual charges, including payment volume, revenue, itemized fees, network costs, refunds, disputes and margin. |

The overview lists transaction reconciliation, dispute and payout monitoring, and portfolio and onboarding analysis as use cases. Consult the linked dataset guides for their table definitions and examples. [Feature and dataset mapping](../../raw/stripe-data-connect-analytical-data-2026-11-07.md#L13-L31)

## Related Pages

- [[source-stripe-connect-margin-reports#Timing and in-scope activity|Connect Dashboard margin reports]]
- [[source-stripe-connect-platform-earnings-report#Dashboard and summary report|Connect platform earnings report]]
- [[source-stripe-data-access-data-in-warehouse#November 2026 Stripe Data Pipeline warehouse access|Data Pipeline access]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-connect-analytical-data-2026-11-07|November 7, 2026 Stripe Connect analytical data overview]]
