---
title: "Stripe API: Billing Meter Event Summary Object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/meter-event-summary/object"
raw_files:
  - "stripe-api-billing-meter-event-summary-object-2026-11-07.md"
tags: [stripe, billing, usage-based, meters, meter-event-summaries]
---

## Overview

The November 7, 2026 [[stripe]] object reference describes a `billing.meter_event_summary` for a specified meter and time range. The numeric `aggregated_value` follows the associated meter's `default_aggregation`. The example is a test-mode summary with `aggregated_value: 10` (raw lines 9–19 and 26–42). The separate Billing Meter Event Summaries overview describes asynchronous aggregation and eventual consistency (overview raw lines 13–15). See [[stripe-usage-based-billing#Core Objects|Meter event summaries]].

## Returned window boundary

The object's timestamps must align with minute boundaries and its `start_time` is inclusive. The same reference describes `end_time` as inclusive in `aggregated_value` and exclusive in the `end_time` attribute (object raw lines 29–42).

The separate [[source-stripe-api-billing-meter-event-summary-list#Query window|List Billing Meter Event Summaries reference]] explicitly documents an exclusive `end_time` for the List query (List raw lines 63–70). The returned object's end-boundary behavior remains unresolved in these captures.

## Raw Sources

- [[raw/stripe-api-billing-meter-event-summary-object-2026-11-07|Billing Meter Event Summary object reference, 2026-11-07]]
- [[raw/stripe-api-billing-meter-event-summary-list-2026-11-07|List Billing Meter Event Summaries API, 2026-11-07]]
- [[raw/stripe-api-billing-meter-event-summary-2026-11-07|Billing Meter Event Summaries overview, 2026-11-07]]
