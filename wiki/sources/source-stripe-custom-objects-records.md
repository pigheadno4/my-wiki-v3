---
title: "Stripe Custom Object Records"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/records"
raw_files:
  - "stripe-custom-objects-records-2026-11-07.md"
tags: [stripe, custom-objects, api-v2, private-preview]
---

## November 2026 Stripe custom object records

The November 7 [[stripe|Stripe]] reference puts record operations under `/v2/extend/objects/<plural_name>`. Create, retrieve, update, list and delete are available through the API and generated SDK. Search uses the API. Every request needs `Stripe-Version: 2026-10-28.preview` or later. Every record request except Delete also needs `Stripe-Custom-Object-Versions` for the desired definition version. Omitting that required header returns `version_required`. Restricted-key **Object Records** Read permits Retrieve, List, Search and reading definitions. Write adds Create, Update and Delete. [Endpoints and headers](../../raw/stripe-custom-objects-records-2026-11-07.md#L9-L24)

### Record data and operations

| Operation | Behavior in the capture |
| --- | --- |
| Create | Send `fields`; the response gives the record, `objrec_` ID, singular object type, definition ID, creation time, live mode, and field values. Unset fields return `null`; references include a lookup URL in responses, including within arrays. |
| Retrieve and List | Retrieve by ID or list newest first. Lists default to 10, with `limit` up to 100. Follow `next_page_url` with the same headers; a null URL ends pagination. Use Search for filtering or sorting. |
| Update | Set provided values, clear optional fields with `null`, and omit unchanged fields. Required fields cannot be cleared. Undeclared version fields return `invalid_fields`, including when set to `null`. Array updates replace the whole array. |
| Delete | Permanently removes the record, returning its ID and object type. Later requests return `not_found`. The Delete request still uses `Stripe-Version`. |

Datetimes use UTC ISO 8601 with exactly three fractional digits. For reference writes, send `type` and `id`; the lookup URL is a read field. The generated Node.js client uses camelCase object names and shows an empty params object before request options for Retrieve and List. [Create, list and mutation](../../raw/stripe-custom-objects-records-2026-11-07.md#L26-L105) · [SDK and field formats](../../raw/stripe-custom-objects-records-2026-11-07.md#L108-L158)

### Create and SDK retry exception

Custom record Create lacks idempotency-key support. A retry can produce duplicate records. The fixture sets `maxNetworkRetries: 0` to disable configurable retry, and the generated SDK can still retry once after certain closed-connection errors. The guide suggests storing your own identifier in a field to reconcile an uncertain result. This exact preview operation is an exception to the broader API v2 replay guidance. [Create retry scope](../../raw/stripe-custom-objects-records-2026-11-07.md#L108-L145)

## Related Pages

- [[source-stripe-api-v2-overview#Idempotent replay]]
- [[source-stripe-api-v2-overview#Lists and response shaping]]
- [[source-stripe-custom-objects-search#November 2026 Stripe custom object Search v2]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]
- [[source-stripe-custom-objects-limitations#November 2026 Stripe custom object limits and limitations]]

## Raw Sources

- [[raw/stripe-custom-objects-records-2026-11-07|Create and manage custom object records guide]]
