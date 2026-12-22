---
title: "Stripe Docs — Set up an A/B test for Authorization Boost"
type: source
date_ingested: 2026-05-08
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/analytics/optimization/a-b-testing"
raw_files:
  - "stripe-payments-analytics-optimization-a-b-testing-2026-11-07.md"
  - "stripe-authorization-boost-ab-test-2025.md"
tags: [stripe, authorization-boost, a-b-testing, adaptive-acceptance, network-tokens, card-account-updater, payment-optimization]
date_updated: 2026-12-20
---

## November 2026 · payments/analytics/optimization/a-b-testing

The November 7, 2026 guide describes a 30-day Dashboard test that estimates the incremental effect of Authorization Boost on card-not-present payment success. Stripe splits eligible payment volume equally between two groups and runs Card account updater in both. Final results arrive 37 days after the test starts. The guide offers an early-access request and describes purchasing Authorization Boost separately.

- **Purpose and billing** (L7–11) — Authorization Boost aims to improve card-not-present payment success and reduce processing costs for businesses on IC+ pricing. The test has no additional cost. Existing optimization features remain billable under the Stripe Services Agreement.
- **Access and setup** (`Request early access`, `Start your test`) — The guide invites users to submit an email address for early access. In the Dashboard’s Optimization page, select **Test for 30 days** from the Test Authorization Boost recommendation, click **Test Authorization Boost**, confirm and click **Start test**.
- **Group configuration** (`How Stripe configures the test`) — Stripe randomly divides eligible payment volume equally. Current features retains the existing configuration plus Card account updater (CAU) if previously disabled. Authorization Boost adds features the account does not already use. If neither Adaptive Acceptance nor Network tokens was in use, both run only in the treatment group. CAU applies to 100% of card-not-present volume because Stripe cannot selectively update credentials by group.
- **Cancellation** (`Cancel your test`) — Admin and Developer roles can select **End Test** from the Optimization page’s overflow menu at any time during the 30 days. Cancellation restores prior optimization settings and prevents another Authorization Boost test for 12 months.
- **Monitoring** (`Monitor your test`) — The Dashboard shows attempted payments, network-authorized payments and their ratio as the payment success rate for each group. Deduplicated metrics can take up to 12 hours to update and may fluctuate during the first week as retries occur. Initial success rates may differ substantially from the Acceptance page’s rates.
- **Final results** (`Interpret your results`) — Stripe allows seven additional days for successful retries of payments that initially failed during the test. Results are available 37 days after initiation, with email notification and a Dashboard summary. Stripe highlights statistically significant changes in green and other changes in grey. Its significance threshold is a probability below 5% of observing the results by chance alone.
- **Incremental impact** (`How Stripe calculates results`) — Stripe groups retries and uses the final outcome to calculate deduplicated success rates. For Adaptive Acceptance and Network tokens, it multiplies the treatment-minus-control success-rate difference by total attempted payment volume during the 30-day test. Stripe separately estimates revenue recovered through updated credentials and adds it only if CAU was absent from the pre-test configuration. These estimates do not guarantee outcomes.
- **After the test** (`Next steps`) — Previously enabled optimizations remain enabled. The results summary offers **Enable Authorization Boost** as a separate purchase action.

> [!info] Earlier evidence
> The sections below retain the 2026-05-08 guide and its original scope. The November update above comes from [a separate URL](https://docs.stripe.com/payments/analytics/optimization/a-b-testing).

## Summary

Guide for running a 30-day A/B test before purchasing Authorization Boost. Free to run (only billed for features already enabled).

## Test Design

- **50/50 split**: Control = current config + CAU; Treatment = current config + all Authorization Boost features not yet enabled
- **CAU exception**: CAU runs on both groups (100% coverage) — card credential updates cannot be applied selectively
- **Adaptive Acceptance / Network tokens**: only in Treatment group if not already enabled (50% coverage)

## Key Rules

| Rule | Detail |
| --- | --- |
| Duration | 30 days |
| Cancel | Admin/Developer roles; Dashboard only |
| After cancel | Reverts to prior config; **12-month cooldown** before re-testing |
| Results available | **37 days** after start (30 test + 7 days for retries) |
| Significance threshold | p < 5% |

## Impact Calculation

- **Adaptive Acceptance + Network tokens**: (treatment rate − control rate) × total attempted volume
- **CAU**: probabilistic recovery estimate (same methodology as optimization page)
- **Without CAU in current config**: total impact = A/B impact + CAU recovery estimate

**Example (without CAU)**: $100K × 2.5% success rate diff = $2,500 + $1K CAU recovery = $3,500

## After the Test

Authorization Boost is a **paid add-on** — purchase via "Enable Authorization Boost" on results page. Pre-existing enabled optimizations remain active post-test. Custom pricing available via Stripe account team.

## Related Pages

- [[stripe-authorization-boost]] — Authorization Boost concept page
- [[source-stripe-payments-optimization]] — Authorization Boost features overview
- [[stripe]] — Stripe company page

## Raw Sources
- [[raw/stripe-payments-analytics-optimization-a-b-testing-2026-11-07|payments/analytics/optimization/a-b-testing · 2026-11-07]]

- [[stripe-authorization-boost-ab-test-2025]] — verbatim webpage content (98 lines; "Request early access" section is a stub)
