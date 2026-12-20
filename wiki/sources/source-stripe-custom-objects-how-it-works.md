---
title: "Stripe Custom Object Architecture and Compatibility"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/how-it-works"
raw_files:
  - "stripe-custom-objects-how-it-works-2026-11-07.md"
tags: [stripe, custom-objects, stripe-apps, api-versioning]
---

## November 2026 Stripe custom object architecture and compatibility

The November 7 [[stripe|Stripe]] guide describes a definition as the schema for one custom object type, including API names, display names and typed fields. A record is one instance with an `objrec_` ID, user data under `fields` and Stripe-managed `object`, `object_definition`, `created`, and `livemode`. Definitions have singular and plural snake-case names, derived from the class or supplied with `@apiName`. Record endpoints use the plural name. The `object` and event types use the singular name. Stripe validates declared field types and validation constraints when writing records. [Definitions, records and field rules](../../raw/stripe-custom-objects-how-it-works-2026-11-07.md#L11-L21)

References can point to a Stripe object or to another custom object in the same app. They return `{ type, id, url }`. Stripe does not check target existence, and deleting the target leaves the reference unchanged. [References](../../raw/stripe-custom-objects-how-it-works-2026-11-07.md#L23-L25)

### Publication and versioned record behavior

During private preview, uploading the Stripe app is the only way this guide documents to create or change definitions. Upload registers them, makes the API endpoints and adds the definitions to the Dashboard. Call the endpoints directly or generate a typed Node.js SDK. All definitions in an app share one semantic version. Every record request names the definition version except Delete. Stripe stores each record once, reads project the specified version's fields, and writes validate against that version. Clients on different versions therefore use the same stored record. Delete removes the record across every version. [App publication and record versioning](../../raw/stripe-custom-objects-how-it-works-2026-11-07.md#L27-L37)

Events identify changed records, and the associated Workflows can start on creation or update and write records in steps. A Stripe app can show records in the Dashboard and let the team change them, including through a full-page app. [Events and app surfaces](../../raw/stripe-custom-objects-how-it-works-2026-11-07.md#L39-L49)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects-define#November 2026 defining Stripe custom objects]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]
- [[source-stripe-custom-objects-events#November 2026 Stripe custom object thin events]]

## Raw Sources

- [[raw/stripe-custom-objects-how-it-works-2026-11-07|How custom objects work architecture guide]]
