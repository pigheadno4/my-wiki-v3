---
title: "November 2026 Ping a Stripe Event Destination"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/events/ping"
raw_files:
  - "stripe-api-v2-core-events-ping-2026-11-07.md"
tags: [stripe, events, api-v2, webhooks]
---

## Send a destination ping

The endpoint describes sending a `ping` event to an Event Destination. The Endive request uses `POST /v2/core/event_destinations/{id}/ping` with bearer authentication and `Stripe-Version: 2026-10-28.endive`. The return contract is an Event object. The illustrated result is non-live with `object=v2.core.event`, `type=v2.core.event_destination.ping` and a destination as `related_object`. The error table gives HTTP 404 `not_found` with the generic resource-not-found description (raw lines 5–15, 19–35, 37–45).

> [!warning] Contradiction
> The request path embeds the same `evt_test_…` identifier returned as the Event's own ID, while `related_object` contains a distinct `ed_test_…` Event Destination ID and URL. The documented operation targets a destination. The example leaves the request identifier and downstream delivery unverified (raw lines 7, 12, 19–35).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-event-destinations#Testing and events]]
- [[stripe-thin-events#Event API and taxonomy]]
- [[source-stripe-api-v2-core-event-destinations]]
- [[source-stripe-api-v2-core-events]]
- [[source-stripe-api-v2-core-events-object#Event envelope and references]]

## Raw Sources

- [[raw/stripe-api-v2-core-events-ping-2026-11-07|Ping an Event Destination API reference]]
