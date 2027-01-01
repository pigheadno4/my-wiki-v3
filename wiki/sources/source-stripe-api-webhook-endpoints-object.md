---
title: "November 2026 Stripe v1 Webhook Endpoint Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/webhook_endpoints/object"
raw_files:
  - "stripe-api-webhook-endpoints-object-2026-11-07.md"
tags: [stripe, webhooks, api-v1]
---

## Event version, subscriptions and signing secret

The v1 `webhook_endpoint` object carries a nullable `api_version` used to render events for that endpoint. The value cannot change after creation. The field description leaves fallback for null unspecified. `enabled_events` is the array of event types, with `['*']` enabling all except types that require explicit selection. The nullable `secret` is the endpoint signing secret and is returned only at creation (raw lines 18–25, 33–43).

- [[source-stripe-api-events-types#October 2025 Clover Balance Settings update event]] — 2025-10-29.clover reference. Dated Balance Settings change event and separate endpoint configuration.

## Object attributes and fixture

The object also includes its unique ID, nullable associated Connect `application`, Unix-second `created`, nullable `description`, `livemode`, metadata, status of `enabled` or `disabled`, and `url`. The example is an empty object, so field behavior comes from the attribute prose. This capture leaves secret rotation and delivery behavior unspecified (raw lines 9–11, 13–49).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-webhook-endpoints#Subscriptions and versions]]
- [[source-stripe-api-webhook-endpoints-create]]
- [[source-stripe-api-webhook-endpoints-update]]
- [[source-stripe-api-versions#Request and event versions]]
- [[source-stripe-api-events-types#Selection and preview scope]]
- [[source-stripe-api-v2-core-event-destinations-object]] for the separate v2 object.

- [[raw/stripe-api-webhook-endpoints-2026-11-07]] — Webhook Endpoints API family and operation map.

- [[raw/stripe-api-webhook-endpoints-list-2026-11-07]] — Webhook Endpoints List reference.

- [[raw/stripe-api-webhook-endpoints-retrieve-2026-11-07]] — Webhook Endpoints Retrieve reference.

## Raw Sources

- [[raw/stripe-api-webhook-endpoints-object-2026-11-07|Webhook Endpoint object API reference]]
