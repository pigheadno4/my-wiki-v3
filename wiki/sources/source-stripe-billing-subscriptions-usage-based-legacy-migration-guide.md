---
title: "Stripe — Migrate Legacy Usage Records to Billing Meters"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy/migration-guide"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-migration-guide-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-legacy-migration-guide-2026-11-07.md"
tags: [stripe, billing, usage-records, meters, migration]
---

## December 29, 2026 · Migrate to billing meters

Stripe recommends Metronome for integrations still using legacy Usage Records that haven’t adopted Billing Meters, and for new integrations. Existing Billing Meters integrations remain fully supported, and this guide explains how to migrate to meters when choosing basic usage-based billing.

- Billing Meters lack the legacy `max` aggregation formula. Create a meter and a new metered Price on the same Product as the old Price.
- Continue sending Usage Records until migration is complete while reporting Meter Events in parallel. Meter usage stays off customer invoices until customers subscribe to the new Price.
- Update an existing subscription schedule or create one if absent, then schedule the Price switch for the billing period end. Use API version `2025-02-24.acacia` or earlier for legacy reporting and schedule updates. Starting with `2025-03-31.basil`, Stripe removes the legacy Usage Records APIs and requires meters for metered Prices.

On November 7, 2026, the guide called Billing Meters Stripe’s “only solution” for usage-based billing (line 9). On December 29, 2026, it recommends Metronome for new integrations and Usage Records users who haven’t adopted meters, confirms continued support for existing meter integrations and makes the basic billing migration an explicit choice (lines 9–13). This resolves the earlier wording conflict. The parallel reporting and schedule update requirements remain unchanged (November lines 58–60 and 173–175, December lines 62–64 and 177–179).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-legacy-migration-guide-2026-12-29|Migrate to billing meters, December 29]] · December 29, 2026, lines 9–23 for product choice and aggregation limits, 33–74 for meter setup and parallel reporting, 90–100 and 177–235 for the scheduled switch, 237–286 for existing schedules and 288–344 for testing and SDK guidance.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Migration scope

The November 7, 2026 [[stripe|Stripe]] migration guide covers moving legacy Usage Records to basic Billing Meters. Meters can record events before a customer has a Subscription, and one Meter can track multiple customers. The guide describes high-throughput reporting and excludes the legacy `max` aggregation formula from this Meter migration path (migration raw lines 7–25).

> [!warning] Contradiction
> The migration capture calls Billing Meters Stripe’s “only solution” for usage-based billing (migration raw line 9). The separate November [[source-stripe-usage-based-billing-recording-usage#Overview|Record usage for billing guide]] recommends Metronome for most new integrations, including adding usage pricing to flat-rate subscriptions ([[raw/stripe-billing-subscriptions-usage-based-recording-usage-2026-11-07|recording raw]] lines 9–17). Use this migration workflow for moving Usage Records to Billing Meters. The two statements establish neither a universal migration requirement nor access for a particular account.

- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Separate legacy pricing context as a pre-migration reference.

## Prepare the Meter and report in parallel

1. Create a Billing Meter. The example sets an event name and `default_aggregation.formula=sum`. Create a new metered Price with `recurring.meter` on the **same Product** as the old Price (migration raw lines 29–54).
2. Keep submitting legacy Usage Records until migration is complete. The guide says the legacy API is removed starting with `2025-03-31.basil`. Use `2025-02-24.acacia` or earlier for the legacy requests. Begin sending Meter Events to `/v1/billing/meter_events` alongside them. Usage sent to the Meter stays off customer invoices until they subscribe to the new Price (migration raw lines 56–72).
3. Optionally query the Meter’s event summaries by Customer and time window. The ingestion example uses a request `identifier` with an idempotency-named placeholder. The sample does not set an HTTP `Idempotency-Key` header (migration raw lines 62–84).

The migration guide’s “one-hour reporting grace” describes the default **invoice finalization** period. The separate [[source-stripe-usage-based-billing-configure-grace-period#Which invoices include usage reported during grace|finalization guide]] describes configurable delay and limits late inclusion to eligible cycle and schedule phase-transition invoices for metered items. Threshold invoices use usage before invoice creation, and a mid-cycle Price change excludes grace-period usage. These timing rules do not establish that usage sent before cutover will be billed on the old Price (migration raw lines 9–13 and 58–60; [[raw/stripe-billing-subscriptions-usage-based-configure-grace-period-2026-11-07|finalization raw]] lines 9–15 and 61–76).

- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — Dated legacy Usage Records route for the pre-migration side of parallel reporting.

- [[source-stripe-billing-subscriptions-usage-based-legacy#March 2025 Basil legacy usage billing retirement]] — 2025-03-31.basil reference. March migration from legacy Usage Records and price fields to Billing Meters.

## Switch Price at a billing-period boundary

List Subscriptions using the old Price and expand `data.schedule`. Update each existing schedule, or create a schedule using `from_subscription` when none exists. Keep the old Price in the current phase and add a phase with the new Price at period end. The existing-schedule example preserves the current phase’s `trial_end` (migration raw lines 86–175 and 177–282).

The surrounding prose requires a Stripe API version on or before `2025-02-24.acacia` for the schedule update. The cURL examples omit the header. Starting with `2025-03-31.basil`, metered Prices must be backed by Meters, per the capture (migration raw lines 173–175 and 222–231).

Test a Customer on the old Price, create or update its schedule and simulate the phase transition, including mock usage reporting if appropriate. The guide describes a validation plan and separately links SDK-only maintenance without migrating Usage Records. No migration was observed (migration raw lines 284–340).

- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Separate interim SDK compatibility guide for integrations retaining Usage Records.

## Related Pages

- [[stripe-usage-based-billing#Ingestion Methods]] — Meter Events and alternate ingestion routes.
- [[source-stripe-billing-subscriptions-usage-based-legacy#Legacy Usage Records and SDK upgrades]] — legacy operation and pre-Basil SDK maintenance.
- [[source-stripe-usage-based-billing-recording-usage#Key takeaways]] — basic Meter usage reporting.
- [[source-stripe-subscriptions-schedules#Updating schedules]] — phase update guidance.
- [[source-stripe-usage-based-billing-configure-grace-period#Which invoices include usage reported during grace]] — eligible usage and finalization paths.

- [[source-stripe-usage-based-billing-recording-usage-api]] — Modern usage-recording API guide.

- [[source-stripe-subscriptions-schedules]] — Separate Subscription Schedules guide.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-legacy-migration-guide-2026-12-29|December 29, 2026 · Migrate to billing meters]]

- [[raw/stripe-billing-subscriptions-usage-based-legacy-migration-guide-2026-11-07|Stripe guide captured November 7, 2026]]
