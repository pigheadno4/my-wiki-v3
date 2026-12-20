---
title: "November 2026 Update a Stripe v1 Webhook Endpoint"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/webhook_endpoints/update"
raw_files:
  - "stripe-api-webhook-endpoints-update-2026-11-07.md"
tags: [stripe, webhooks, api-v1]
---

## Edit delivery settings or disable an endpoint

`POST /v1/webhook_endpoints/{id}` updates an existing webhook endpoint. It requires the endpoint ID. Optional fields are `description`, `disabled`, `enabled_events`, `metadata` and `url`. Set `disabled=true` to disable the endpoint. The `['*']` event selection enables all events except types that require explicit selection. The dated Update enum is in raw lines 61–796. The endpoint returns the updated object on success or raises an error. The capture gives no exact error codes or queued-delivery effects (raw lines 5–25, 48–60, 798–806).

- [[source-stripe-api-events-types#October 2025 Clover Balance Settings update event]] — 2025-10-29.clover reference. Dated balance_settings.updated choice for Webhook Endpoint Update enabled_events.

## Endive request and disabled response

The example first creates a sample endpoint. The `2026-10-28.endive` Update request retains two charge event types and submits a new URL without a `disabled` parameter. The non-live response shows the new URL and `status=disabled`. The sample leaves the reason for the status and any default disable effect unverified (raw lines 9–46).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-webhook-endpoints#v1 endpoint operations]]
- [[stripe-webhook-endpoints#Subscriptions and versions]]
- [[source-stripe-api-webhook-endpoints-create]]
- [[source-stripe-api-webhook-endpoints-object#Event version, subscriptions and signing secret]] for the create-time event version.
- [[source-stripe-api-events-types#Selection and preview scope]]
- [[source-stripe-api-v2-core-event-destinations-update]] for the separate v2 operation.

## Raw Sources

- [[raw/stripe-api-webhook-endpoints-update-2026-11-07|Update a webhook endpoint API reference]]
