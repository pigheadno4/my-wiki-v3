---
title: "Stripe API: Billing Meter Event Summary Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/meter-event-summary/object"
raw_files:
  - "stripe-api-billing-meter-event-summary-object-2026-12-29.md"
  - "stripe-api-billing-meter-event-summary-object-2026-11-07.md"
tags: [stripe, billing, usage-based, meters, meter-event-summaries]
---

## December 29, 2026 · The Billing Meter Event Summary object

The December 29, 2026 object reference includes events at `start_time` and excludes events at `end_time` when calculating `aggregated_value` for a `billing.meter_event_summary`.

Both timestamps must align with minute boundaries. The associated meter’s `default_aggregation` determines the aggregation strategy.

On November 7, 2026, the `aggregated_value` description included `end_time`, while the `end_time` attribute excluded it (lines 29–33). On December 29, 2026, both descriptions exclude `end_time` (lines 29–33). Both captures retain an inclusive start and require both timestamps to align with minute boundaries (lines 32–33 and 41–42 in each capture). The revised wording resolves the documentation conflict without establishing a runtime change.

Evidence — [[raw/stripe-api-billing-meter-event-summary-object-2026-12-29|The Billing Meter Event Summary object, December 29]] · Attributes, lines 29–33 and 38–42

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe]] object reference describes a `billing.meter_event_summary` for a specified meter and time range. The numeric `aggregated_value` follows the associated meter's `default_aggregation`. The example is a test-mode summary with `aggregated_value: 10` (raw lines 9–19 and 26–42). The separate Billing Meter Event Summaries overview describes asynchronous aggregation and eventual consistency (overview raw lines 13–15). See [[stripe-usage-based-billing#Core Objects|Meter event summaries]].

## Returned window boundary

The object's timestamps must align with minute boundaries and its `start_time` is inclusive. The same reference describes `end_time` as inclusive in `aggregated_value` and exclusive in the `end_time` attribute (object raw lines 29–42).

The separate [[source-stripe-api-billing-meter-event-summary-list#Query window|List Billing Meter Event Summaries reference]] explicitly documents an exclusive `end_time` for the List query (List raw lines 63–70). The returned object's end-boundary behavior remains unresolved in these captures.

## Raw Sources

- [[raw/stripe-api-billing-meter-event-summary-object-2026-12-29|December 29, 2026 · The Billing Meter Event Summary object]]

- [[raw/stripe-api-billing-meter-event-summary-object-2026-11-07|Billing Meter Event Summary object reference, 2026-11-07]]
- [[raw/stripe-api-billing-meter-event-summary-list-2026-11-07|List Billing Meter Event Summaries API, 2026-11-07]]
- [[raw/stripe-api-billing-meter-event-summary-2026-11-07|Billing Meter Event Summaries overview, 2026-11-07]]
