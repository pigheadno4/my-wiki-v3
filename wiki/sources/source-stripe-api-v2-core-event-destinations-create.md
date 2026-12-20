---
title: "November 2026 Create a Core Event Destination API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/event-destinations/create"
raw_files:
  - "stripe-api-v2-core-event-destinations-create-2026-11-07.md"
tags: [stripe, api-v2, event-destinations, webhooks, api-reference]
---

## Choose transport, payload, and event scope

`POST /v2/core/event_destinations` requires `name`, `type`, `enabled_events`, and `event_payload`. Transport can be Amazon EventBridge, Azure Event Grid, or a webhook endpoint and cannot change after creation. A live webhook target requires HTTPS, and a sandbox also supports HTTP. Snapshot payloads contain API-version-rendered resource objects. Thin notifications carry an unversioned reference for fetching the complete event or the resource's current state. `snapshot_api_version` is for snapshots only. (Raw lines 62–95 and 115–119.)

The optional `events_from` array scopes the subscription along with `enabled_events`. The reference lists `@self` for the owner, `@accounts` for other managed v1 and v2 accounts, `@organization_members` for direct organization members, and `@organization_members/@accounts` for accounts connected to platform accounts in the organization. (Raw lines 100–101.)

- [[source-stripe-api-v2-core-event-destinations-object#March 2026 preview Azure Event Grid destinations]] — 2026-03-25.preview reference. Dated Azure Event Grid destination configuration, readback and disabled reason.

- [[source-stripe-api-v2-core-event-destinations-object#March 2026 Dahlia event-source migration]] — 2026-03-25.dahlia reference. Dated event-source migration and separate Event Destination schema routes.

- [[source-stripe-api-v2-core-event-destinations-object#April 2026 Dahlia Azure Event Grid destinations]] — 2026-04-22.dahlia reference. Dated Dahlia Azure event destination and disabled reason.

- [[source-stripe-custom-objects-events#November 2026 Stripe custom object thin events]] — Custom object event identity, record retrieval and destination scope.

- [[source-stripe-event-destinations-eventbridge#November 2026 Stripe Amazon EventBridge destination]] — EventBridge partner event source setup, delivery and account context.

## Request the signing secret at creation

Public API clients must include `webhook_endpoint.signing_secret` in the create request's `include` array to receive it at creation and cannot retrieve it later. The separate selector `webhook_endpoint.url` includes the normally redacted URL. The non-live Endive fixture requests the URL only and shows a null signing secret on an enabled thin webhook for `v1.billing.meter.error_report_triggered`. The fixture supplies no evidence of event delivery. (Raw lines 11–60 and 103–110.)

The operation returns an Event Destination. Its 400 errors cover missing or expired Azure authorization and invalid Azure partner configuration. HTTP 409 `idempotency_error` covers retry parameters that differ. (Raw lines 121–132.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-event-destinations#Lifecycle operations|Core Event Destination operations]]
- [[source-stripe-api-v2-core-event-destinations-object|Core Event Destination Object]]
- [[source-stripe-api-includable-response-values|API v2 include-dependent response values]]
- [[source-stripe-api-v2-core-events-event-types|Public thin event types]]

## Raw Sources

- [[raw/stripe-api-v2-core-event-destinations-create-2026-11-07|November 2026 Create Core Event Destination reference]]
