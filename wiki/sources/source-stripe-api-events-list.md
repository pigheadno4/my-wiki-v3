---
title: "Stripe — List v1 snapshot events"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/events/list"
raw_files:
  - "stripe-api-events-list-2026-12-29.md"
  - "stripe-api-events-list-2026-11-07.md"
tags: [stripe, api-v1, events, webhooks, snapshot-events, pagination]
---

## December 29, 2026 · List all events

`GET /v1/events` lists up to 30 days of snapshot events for the requesting account. A platform must request each connected account’s events as that account using the `Stripe-Account` header.

- Stripe renders event data using the creation-time `api_version`, regardless of the current API version or request’s `Stripe-Version` header.
- `delivery_success=false` includes both pending events and events that exhausted delivery attempts to a webhook endpoint. Listing events does not request redelivery.

November 7, 2026 (line 7) described the 30-day window and creation-time rendering without specifying account scope. December 29, 2026 (line 7) retains both rules and explicitly excludes connected-account events from a platform’s own list, documenting `Stripe-Account` for requests as a connected account. The curl example adds a trailing colon to the key argument and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 13–15). The response, filters and pagination are unchanged (both dates, lines 18–107).

Evidence — [[raw/stripe-api-events-list-2026-12-29|List all events, December 29]] · December 29, 2026, line 7 for account scope and rendering, lines 11–15 and 27–30 for example versions, lines 82–107 for filters, pagination and returns.

Related — [[stripe]] · [[stripe-event-destinations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/events`, which lists snapshot Events going back up to 30 days. Stripe renders each event's data according to its creation-time API version, recorded in that Event's `api_version`. Changing the list request's header or the current account API version does not re-render older event data (raw lines 5–15).

The request fixture sets `Stripe-Version: 2026-10-28.endive` and `limit=3`. Its non-live `setup_intent.created` example carries event `api_version: 2019-02-19`; the header and stored event version describe different parts of the example (raw lines 11–30 and 64–76).

## Filters and pagination

- `created` filters by creation date. `delivery_success` filters by whether all webhooks were delivered successfully. Setting it to `false` includes events that are pending or have exhausted delivery attempts to a webhook endpoint (raw lines 82–88).
- Set `type` to an event name or wildcard group using `*`, or use `types` for up to 20 specific names. The two filters are mutually exclusive (raw lines 99–103).
- `ending_before` and `starting_after` are object-ID cursors. `limit` is 1–100 and defaults to 10. The response returns individual event objects in `data`, with an empty array when no more are available (raw lines 90–107).

Filtering provides a view of delivery state. The capture gives no redelivery action or webhook retry schedule. The list's 30-day window does not establish a universal storage period.

## Related

- [[source-stripe-api-events]] — v1 snapshot Events overview and routes.
- [[source-stripe-api-events-object]] — event data, version and delivery-related fields.
- [[source-stripe-api-events-types]] — exact v1 event names and triggers.
- [[source-stripe-api-versions#Request and event versions]] — retrieved events and separately versioned destination deliveries.
- [[stripe-cli#Checkout-Relevant Workflows]] — CLI listening and forwarding for webhook development.

## Raw Sources

- [[raw/stripe-api-events-list-2026-12-29|December 29, 2026 · List all events]]

- [[raw/stripe-api-events-list-2026-11-07|List all events, captured 2026-11-07]]
