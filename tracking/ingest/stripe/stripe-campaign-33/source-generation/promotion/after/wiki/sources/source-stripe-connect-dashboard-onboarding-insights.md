---
title: "November 2026 Connect Dashboard Onboarding Insights"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/onboarding-insights"
raw_files:
  - "stripe-connect-dashboard-onboarding-insights-2026-11-07.md"
tags: [stripe, connect, dashboard, onboarding, analytics]
---

## November 2026 Connect Dashboard Onboarding Insights

The November 7, 2026 [[stripe|Stripe]] guide defines the Onboarding Insights metrics on the Connect compliance page. They cover hosted or embedded onboarding for connected accounts with platform controls enabled. API-only onboarding and accounts without platform controls are excluded, including on platforms with a mix of onboarding channels (raw lines 9–13).

### Conversion metrics and funnel

All three rates are measured from onboarding start. For hosted onboarding, start is the first Account Link click. For embedded onboarding, it is the component render (raw lines 15–36).

| Metric | Outcome |
| --- | --- |
| Submitted within 24 hours | Explicit submission of the onboarding application. |
| Enabled within 7 days | All initially requested capabilities are enabled, excluding local payment methods. |
| First charge within 14 days | First successful card payment or first payout. |

The chart counts accounts reaching each step and drop-off from the previous step. Counts need not decline in order. Authentication may be skipped, collection may be prefilled, optional or nonblocking, and cohorts can combine different account setups or configuration periods. A first payment or payout can occur before all initially requested capabilities are enabled. Filter to comparable populations or date ranges when interpreting the funnel (raw lines 23–50).

### Cohort and data freshness

The date range selects accounts that started onboarding in the range. Other filters cover country, business type and hosted versus embedded onboarding. Options appear when there is enough data, with no sufficiency threshold stated. Data starts April 4, 2026 and refreshes daily. The most recent data is typically from two days earlier (raw lines 52–63).

- [[source-stripe-data-connect-analytical-data-merchants#November 2026 Connect analytical merchants data]] — Connect merchant table, account segmentation and schema example caveats.

## Related Pages

- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding]] — Implementation and account readiness.
- [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]] — Separate API-only account lifecycle and verification.

## Raw Sources

- [[raw/stripe-connect-dashboard-onboarding-insights-2026-11-07|Connect Dashboard Onboarding Insights, captured 2026-11-07]]
