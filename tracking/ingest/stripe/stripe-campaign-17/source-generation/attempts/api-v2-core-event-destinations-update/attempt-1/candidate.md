---
title: "November 2026 Update a Core Event Destination API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/event-destinations/update"
raw_files:
  - "stripe-api-v2-core-event-destinations-update-2026-11-07.md"
tags: [stripe, api-v2, event-destinations, webhooks, api-reference]
---

## Change event selection or the webhook target

`POST /v2/core/event_destinations/{id}` returns an updated Event Destination. Optional inputs include metadata, description, name, the event types in `enabled_events`, and a new webhook target. Name and description do not control routing. The reference says event scopes are configured at creation. Live webhook targets require HTTPS, while sandbox targets can also use HTTP. (Raw lines 5–25 and 62–87.)

The optional `include` entry `webhook_endpoint.url` requests the normally redacted target URL. The Endive example updates the description and enabled Billing event types, requests the URL, and returns a disabled non-live destination with a URL and null signing secret. The request includes no status mutation and shows no delivery or secret rotation. The error table lists 404 `not_found` and 409 `idempotency_error` for retry parameters that differ. (Raw lines 11–60 and 70–94.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-event-destinations#Lifecycle operations|Core Event Destination operations]]
- [[source-stripe-api-v2-core-event-destinations-object|Core Event Destination Object]]
- [[source-stripe-api-v2-core-event-destinations-create#Request the signing secret at creation|Signing-secret access at creation]]
- [[source-stripe-api-includable-response-values|API v2 include-dependent response values]]

## Raw Sources

- [[raw/stripe-api-v2-core-event-destinations-update-2026-11-07|November 2026 Update Core Event Destination reference]]
