---
title: "November 2026 Stripe Connect Analytical Merchants Data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/connect-analytical-data/merchants"
raw_files:
  - "stripe-data-connect-analytical-data-merchants-2026-11-07.md"
tags: [stripe, connect, merchants, sigma]
---

## November 2026 Connect analytical merchants data

The November 7, 2026 [[stripe|Stripe]] guide defines `connect_merchants` as a wide current-state dimension for active and disconnected platform relationships. It includes all v1 Accounts and v2 Accounts with the `merchant` configuration. The documented grain is one row per `connected_account_merchant_id`, with approximately T−1 day freshness. [Account scope, grain and freshness](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L7-L23) · [Current-state dimension](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L60-L62)

### Interpret connection and milestone fields

The table records platform and connected-account IDs, connection and disconnection timestamps, and current active status. A null `connected_at` can represent onboarding started before the relationship completed. `capability_summary_status` can be undetermined. Legal entity type and the behavior fields are visible to controlling platforms only. The behavior fields document fee, loss and requirement-collection responsibilities and, separately, which Stripe Dashboard the account can access. [Identity and visibility](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L64-L103)

For milestone comparisons, use the latest coverage start among the milestones involved. `completed_onboarding_at` is available from May 2025, `capabilities_fully_enabled_at` from December 2025, and `last_visited_onboarding_step_at` from April 2026. Before coverage, null can indicate that the event was not captured. The table describes first occurrences for onboarding milestones and their device and surface data, with `last_visited_onboarding_step_at` expressly giving the most recent step event. Activation fields record the first card payment, first non-card payment and first payout through the platform. [Historical coverage](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L25-L31) · [Onboarding and activation fields](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L105-L134)

### Read the sample cohorts and joins at their actual scope

- The starter derives `NOT_STARTED`, but the printed `WHERE started_onboarding_at >= TIMESTAMP '2025-12-01 00:00:00'` excludes rows with a null start. The later funnel and activation examples add active-connection filters and use the December 2025 cohort boundary for milestone comparisons. [Starter SQL](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L33-L58) · [Funnel and activation examples](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L136-L187)
- In the segmentation example, the query uses `connect_controller_fees_payer` and `connect_controller_dashboard_type`. The schema table instead prints `responsibilities_fee_collector` and `dashboard`. Keep both as captured and check the available schema before using the sample. The guide leaves their alias relationship unspecified. [Behavior column names](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L84-L103) · [Segmentation SQL](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L189-L207)
- The financial-summary example joins `connect_merchants` to `account_financial_summary_hourly` on both `platform_merchant_id` and `connected_account_merchant_id`. That join expresses the relationship scope separately from the merchant table's stated row grain. [Joined account and monthly financial example](../../raw/stripe-data-connect-analytical-data-merchants-2026-11-07.md#L209-L232)

## Related Pages

- [[source-stripe-data-connect-analytical-data#November 2026 Connect analytical data overview|Connect analytical datasets]]
- [[source-stripe-data-connect-analytical-data-financial-summary#November 2026 Connect analytical financial summary|Connect analytical financial summary]]
- [[source-stripe-connect-dashboard-onboarding-insights#Cohort and data freshness|Dashboard onboarding cohort and freshness]]

## Raw Sources

- [[raw/stripe-data-connect-analytical-data-merchants-2026-11-07|November 7, 2026 Stripe Connect analytical merchants data]]
