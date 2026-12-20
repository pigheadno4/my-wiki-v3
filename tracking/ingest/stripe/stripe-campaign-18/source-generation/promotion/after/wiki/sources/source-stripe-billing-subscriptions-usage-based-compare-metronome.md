---
title: "Stripe — Compare Basic Usage-based Billing and Metronome"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/compare-metronome"
raw_files:
  - "stripe-billing-subscriptions-usage-based-compare-metronome-2026-11-07.md"
tags: [stripe, billing, meters, metronome, usage-based]
---

## Product selection and responsibility

The November 7, 2026 [[stripe|Stripe]] comparison recommends [[metronome|Metronome]] for new usage-based integrations and continues to support existing basic Billing Meters users without requiring migration. Metronome handles metering, rating and billing, while Stripe handles collection, tax calculation and revenue recognition for the integration. Stripe recommends evaluating migration for prepaid credits and drawdown, enterprise commits or ramp schedules, dimensional or composite pricing, real-time usage and high-volume events (comparison raw lines 9–37).

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — Stripe-to-Metronome migration design after choosing the billing platform.

## Pricing, credit and ingestion differences

Both paths list pay-as-you-go, flat fee with overages, credit-based pricing, usage recording, alerts and thresholds, invoicing, collection and revenue recognition. Basic credits reconcile at invoice time and customers can exceed the account balance during the cycle. Metronome lists real-time credit handling, prepaid drawdown, contracts with commits and minimums, ramps, dimensional pricing, multi-dimensional metering and high-volume ingestion. The matrix describes basic high-volume ingestion as limited and does not mark real-time usage visibility as supported for basic billing. This comparison is about the real-time capability. For processed usage queries see [[source-stripe-api-billing-meter-event-summary-list]] (comparison raw lines 39–74).

## Stripe product compatibility

| Product | Basic Billing Meters | Metronome path in this matrix |
| --- | --- | --- |
| Automatic Tax | Supported | Supported |
| Checkout | Supported | Limited. Requires custom API calls and webhook configuration. |
| Connect, Adaptive Pricing, Workflows and Stripe Dashboard | Supported | No support indicated in this matrix. |

These are dated integration-support entries, not an eligibility result. In the separately documented side-by-side pattern, the existing **Stripe Subscription** flow continues to use its Checkout, Adaptive Pricing or Payment Links while Metronome tracks usage and pushes a separate invoice against the same Stripe Customer. The usage invoice uses Stripe Invoicing payment flows. The matrix describes the Metronome billing path and does not prohibit the separate Stripe Subscription flow (comparison raw lines 76–89; [[raw/stripe-billing-how-metronome-works-with-stripe-2026-11-07|architecture raw]] lines 42–63 and 76–80).

## Related Pages

- [[stripe-usage-based-billing#Definition]] — basic and legacy paths and the Metronome route.
- [[source-stripe-billing-how-metronome-works-with-stripe#Overview]] — native and side-by-side architecture.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — migration scope.
- [[source-stripe-usage-based-billing-how-it-works#Metronome versus basic Billing Meters]] — basic Billing Meter lifecycle.
- [[source-metronome-integrations-invoice-integrations-stripe]] — Metronome’s Stripe configuration route.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-compare-metronome-2026-11-07|Stripe guide captured November 7, 2026]]
