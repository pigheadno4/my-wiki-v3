---
title: "November 2026 Stripe API v2 Retrieve an Event"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/events/retrieve"
raw_files:
  - "stripe-api-v2-core-events-retrieve-2026-11-07.md"
tags: [stripe, events, api-v2]
---

## Retrieve a recent Event by ID

`GET /v2/core/events/{id}` retrieves details for an Event created in the last 30 days. Supply the Event's unique ID, which may have been delivered to an Event Destination. The request fixture uses bearer authentication and `Stripe-Version: 2026-10-28.endive`. The success response is an Event object. The error table gives HTTP 404 `not_found` with the generic resource-not-found description (raw lines 7, 11–15, 58–66). For the separate related resource lookup, see [[source-stripe-api-v2-core-events#Thin events and follow-up fetches|Core Events thin payload and follow-up fetches]].

## Billing Meter example

The non-live response has `object=v2.core.event`, `type=v1.billing.meter.error_report_triggered` and a related Billing Meter URL under `/v1/billing/meters/`. The fixture has one invalid meter event with a missing customer mapping key under `data.reason`. The top-level `reason` and `context` are null (raw lines 19–56).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-thin-events#Payload and retrieval]]
- [[source-stripe-api-v2-core-events]]
- [[source-stripe-api-v2-core-events-object#Event envelope and references]]
- [[source-stripe-usage-based-billing-recording-usage-api#Key takeaways]] for Billing Meter thin-event handling.
- [[source-stripe-api-events-retrieve]] for the v1 snapshot route.

## Raw Sources

- [[raw/stripe-api-v2-core-events-retrieve-2026-11-07|Retrieve an Event API reference]]
