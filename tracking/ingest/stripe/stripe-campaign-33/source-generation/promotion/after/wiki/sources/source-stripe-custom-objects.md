---
title: "Stripe Custom Objects Overview"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects"
raw_files:
  - "stripe-custom-objects-2026-11-07.md"
tags: [stripe, custom-objects, stripe-apps, private-preview]
---

## November 2026 Stripe custom objects overview

The November 7 [[stripe|Stripe]] overview describes custom objects as typed business records alongside native Stripe data. A definition can reference objects such as Customer, Invoice and Subscription. Keep the existing system of record and bring over the necessary data, or use custom objects as the system of record. Stripe describes TypeScript definitions packaged in a Stripe app, with upload creating the object API endpoints. The private-preview access form requests access by email. [Object model and access](../../raw/stripe-custom-objects-2026-11-07.md#L9-L28)

### Private-preview capabilities

- Use `/v2/extend/objects/<plural_name>` to create, retrieve, update, list, search, or delete records. The preview lists a typed Node.js SDK generated from definitions, typed fields and validation, and publication of new definition versions as schemas change.
- Each definition has events for changes to its records. Workflows can trigger from custom objects and use steps to create or update records.
- The native Stripe Dashboard can display definitions and view, search or filter records in read-only mode. Stripe Apps can supply separate custom Dashboard views and full-page apps.
- The preview operates within one Stripe account and excludes cross-account sharing. The examples include devices attached to subscriptions, shipments alongside invoices, reservations and operations apps.

[Use cases](../../raw/stripe-custom-objects-2026-11-07.md#L30-L40) · [Capabilities and scope](../../raw/stripe-custom-objects-2026-11-07.md#L42-L64)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects-how-it-works#November 2026 Stripe custom object architecture and compatibility]]
- [[source-stripe-custom-objects-get-started#November 2026 Stripe custom objects getting started]]
- [[source-stripe-custom-objects-define#November 2026 defining Stripe custom objects]]
- [[source-stripe-custom-objects-limitations#November 2026 Stripe custom object limits and limitations]]

## Raw Sources

- [[raw/stripe-custom-objects-2026-11-07|Custom objects private-preview overview]]
