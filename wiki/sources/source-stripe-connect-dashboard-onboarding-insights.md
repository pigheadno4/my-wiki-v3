---
title: "November 2026 Connect Dashboard Onboarding Insights"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/onboarding-insights"
raw_files:
  - "stripe-connect-dashboard-onboarding-insights-2026-12-29.md"
  - "stripe-connect-dashboard-onboarding-insights-2026-11-07.md"
tags: [stripe, connect, dashboard, onboarding, analytics]
---

## December 29, 2026 · View onboarding insights

Connect platforms can use the compliance page to identify where connected accounts drop off, down to individual requirements collection pages. Metrics cover hosted or embedded onboarding only for accounts with platform controls enabled.

- Measure from the first hosted account link click or embedded component render. The rates track explicit submission within 24 hours, enablement of all initially requested capabilities except local payment methods within 7 days, and a first successful card payment or first payout within 14 days.
- Funnel counts can rise between steps. Accounts can skip steps or make a first payment or receive a payout before full enablement. Filter by onboarding start date and comparable account characteristics. Data starts April 4, 2026, refreshes daily and typically trails by two days.

On November 7, 2026, the guide described requirements collection as a funnel stage and moved directly from non-sequential funnel guidance to filters (lines 33, 38–54). On December 29, 2026, it added page-level drop-off and a table of step names and descriptions (lines 52–109). Eligibility, conversion definitions and data freshness stayed the same (November 7, lines 13–21, 61–63 and December 29, lines 13–21, 120–122).

Evidence — [[raw/stripe-connect-dashboard-onboarding-insights-2026-12-29|View onboarding insights, December 29]] · December 29, 2026, lines 13–36 for scope and metrics, 38–50 for non-sequential steps, 52–109 for Requirements collection drop-off and 111–122 for filters and freshness.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-dashboard-onboarding-insights-2026-12-29|December 29, 2026 · View onboarding insights]]

- [[raw/stripe-connect-dashboard-onboarding-insights-2026-11-07|Connect Dashboard Onboarding Insights, captured 2026-11-07]]
