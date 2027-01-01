---
title: "November 2026 Core Event Destinations API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/event-destinations"
raw_files:
  - "stripe-api-v2-core-event-destinations-2026-11-07.md"
tags: [stripe, api-v2, event-destinations, webhooks, api-reference]
---

## Destination transports and payloads

Stripe Event Destinations can receive events through webhook endpoints, Amazon EventBridge, or Azure Event Grid. The family supports thin and snapshot event payloads. The overview does not provide a transport-by-payload compatibility matrix or delivery requirements. (Raw line 37.)

## Destination operations

| Operation | API v2 endpoint |
| --- | --- |
| Create | `POST /v2/core/event_destinations` |
| Update | `POST /v2/core/event_destinations/{id}` |
| Retrieve | `GET /v2/core/event_destinations/{id}` |
| List | `GET /v2/core/event_destinations` |
| Delete | `DELETE /v2/core/event_destinations/{id}` |
| Disable | `POST /v2/core/event_destinations/{id}/disable` |
| Enable | `POST /v2/core/event_destinations/{id}/enable` |

Use the linked operation references for inputs, prerequisites and errors. (Raw lines 7–35.)

- [[source-stripe-api-v2-core-events-ping#Send a destination ping]] — Send a test ping and read the documented Event ID versus Event Destination ID fixture discrepancy.

- [[raw/stripe-changelog-acacia-2024-10-28-event-destinations-api-2026-11-07]] — 2024-10-28.acacia reference. Event Destinations v2 rollout for webhook and Amazon EventBridge subscriptions.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-event-destinations#Overview|Stripe Event Destinations]]
- [[source-stripe-api-v2-core-event-destinations-object|Core Event Destination Object]]
- [[source-stripe-api-v2-core-event-destinations-create|Create an Event Destination]]
- [[source-stripe-api-v2-core-event-destinations-update|Update an Event Destination]]
- [[source-stripe-api-v2-core-events-ping|Ping an Event Destination]]
- [[stripe-webhook-endpoints#v1 endpoint operations|Webhook Endpoints v1]]
- [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery|Subscription webhook delivery]]

- [[raw/stripe-api-v2-core-event-destinations-delete-2026-11-07]] — Event Destinations Delete reference.

- [[raw/stripe-api-v2-core-event-destinations-disable-2026-11-07]] — Event Destinations Disable reference.

- [[raw/stripe-api-v2-core-event-destinations-enable-2026-11-07]] — Event Destinations Enable reference.

- [[raw/stripe-api-v2-core-event-destinations-retrieve-2026-11-07]] — Event Destinations Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-core-event-destinations-2026-11-07|November 2026 Core Event Destinations family reference]]
