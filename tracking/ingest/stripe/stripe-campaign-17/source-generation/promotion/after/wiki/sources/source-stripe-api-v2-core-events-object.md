---
title: "November 2026 Stripe API v2 Event Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/events/object"
raw_files:
  - "stripe-api-v2-core-events-object-2026-11-07.md"
tags: [stripe, events, api-v2]
---

## Event envelope and references

The Event object has `object=v2.core.event`, a unique `id`, a `type`, creation timestamp and `livemode`. Nullable `changes` contains before and after changes for the primary related object. Nullable `context` is the authentication context needed to fetch an event or its related object. Nullable `data` holds additional event data, and nullable top-level `reason` describes the reason for the event. Nullable `related_object` references a relevant API resource. When a thin event has a corresponding snapshot event, nullable `snapshot_event` carries that snapshot Event ID (raw lines 48–81).

- [[source-stripe-api-v2-core-events-ping#Send a destination ping]] — Destination ping example with a separate Event envelope and related Event Destination.

## Billing Meter example

The non-live fixture has a `v2.core.event` envelope with `type=v1.billing.meter.error_report_triggered` and a related Billing Meter URL under `/v1/billing/meters/`. Its `data.reason` contains validation error details and its top-level `reason` and `context` are null. The fixture illustrates the Event object (raw lines 9–46). See [[source-stripe-api-v2-core-events#Thin events and follow-up fetches|Core Events thin payload and follow-up fetches]] for the notification and retrieval workflow.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-thin-events#Payload and retrieval]]
- [[source-stripe-api-v2-core-events]]
- [[source-stripe-api-v2-overview#Events, testing, and logs]]
- [[source-stripe-api-events-object]] for the v1 snapshot Event object.

- [[source-stripe-api-v2-core-events-ping]] — Test an Event Destination through the separately documented Ping API and its example mismatch.

## Raw Sources

- [[raw/stripe-api-v2-core-events-object-2026-11-07|Event object API reference]]
