---
title: "Stripe Custom Object Thin Events"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/events"
raw_files:
  - "stripe-custom-objects-events-2026-11-07.md"
tags: [stripe, custom-objects, thin-events, event-destinations]
---

## November 2026 Stripe custom object thin events

The November 7 [[stripe|Stripe]] guide gives each custom object definition three thin event types: `v2.extend.objects.<singular_name>.created`, `.updated`, and `.deleted`. Event names use the singular API name, while record API paths use the plural. For example, `v2.extend.objects.shipment.updated` corresponds to the `/v2/extend/objects/shipments` resource path. [Event names](../../raw/stripe-custom-objects-events-2026-11-07.md#L9-L21)

Create a webhook or Amazon EventBridge event destination through the API and list event types in `enabled_events`. With a restricted key, use Write on Webhook Endpoints, Event Destinations for the key that subscribes. That permission is separate from Object Records. The `2026-10-28.preview` webhook fixture uses `events_from: ["@self"]`, `event_payload: "thin"`, and requests `webhook_endpoint.signing_secret` at creation. Store the returned secret securely because the API will not retrieve it again. During private preview, Workbench cannot select custom object event types and subscriptions cannot receive custom object events from other accounts. [Destination and preview conditions](../../raw/stripe-custom-objects-events-2026-11-07.md#L23-L45)

### Related object and deletion

The payload identifies the record without its field values or a list of changes. Retrieve current state at `related_object.url` and select the definition version with `Stripe-Custom-Object-Versions`. For the event itself, use `GET /v2/core/events/:id`, or list a record's events using `GET /v2/core/events?object_id=<record_id>`. A deleted record is removed immediately. Retrieving it after its deletion event returns `not_found`. The guide recommends waiting for workflows or other systems to finish processing before deleting records they need. [Payload and retrieval](../../raw/stripe-custom-objects-events-2026-11-07.md#L47-L75)

## Related Pages

- [[stripe-thin-events#Payload and retrieval]]
- [[source-stripe-api-v2-core-event-destinations-create#Choose transport, payload, and event scope]]
- [[source-stripe-api-v2-core-event-destinations-create#Request the signing secret at creation]]
- [[source-stripe-custom-objects-apps-and-workflows#November 2026 Stripe custom objects in apps and workflows]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]

## Raw Sources

- [[raw/stripe-custom-objects-events-2026-11-07|Custom object event guide]]
