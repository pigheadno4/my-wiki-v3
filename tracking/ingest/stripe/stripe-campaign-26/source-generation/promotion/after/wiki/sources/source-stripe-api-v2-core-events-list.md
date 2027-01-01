---
title: "November 2026 Stripe API v2 List Events"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/events/list"
raw_files:
  - "stripe-api-v2-core-events-list-2026-11-07.md"
tags: [stripe, events, api-v2]
---

## List and filter events

`GET /v2/core/events` lists events going back up to 30 days. Optional filters are a `created` timestamp range, the primary `object_id` used to find related events, and `types` with at most 20 exact event names. `limit` sets the page size and `page` selects the requested page. The response returns `data` and nullable `next_page_url` and `previous_page_url` fields. Each URL becomes null when there is no page in its direction. The capture specifies neither a sort order nor a numeric page-size range (raw lines 7, 65–93).

- [[source-stripe-api-v2-overview#March 2025 Basil v2 Events and Event Destinations pagination]] — 2025-03-31.basil reference. Historical page token removal on two v2 List endpoints and later parameter discrepancy.

- [[raw/stripe-changelog-clover-2025-10-29-v2-events-api-filtering-2026-11-07]] — 2025-10-29.clover reference. Dated Events v2 List filtering inputs.

## Illustrated event

The `2026-10-28.endive` example filters by a Billing Meter ID. It returns a non-live `v2.core.event` with type `v1.billing.meter.error_report_triggered` and a related meter URL under `/v1/billing/meters/`. The event's `data.reason` reports an invalid usage event whose payload lacks the configured customer mapping key. The top-level Event `reason` and both list page URLs are null in this fixture (raw lines 11–63).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-thin-events#Event API and taxonomy]]
- [[source-stripe-api-v2-core-events]]
- [[source-stripe-api-v2-core-events-event-types]]
- [[stripe-node-sdk#Thin Notification Handlers in 22.6.0]]
- [[source-stripe-api-events-list]] for v1 snapshot Events List.

## Raw Sources

- [[raw/stripe-api-v2-core-events-list-2026-11-07|List Events API reference]]
