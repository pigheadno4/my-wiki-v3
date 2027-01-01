---
title: "Stripe Custom Object Records"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/records"
raw_files:
  - "stripe-custom-objects-records-2026-12-29.md"
  - "stripe-custom-objects-records-2026-11-07.md"
tags: [stripe, custom-objects, api-v2, private-preview]
---

## December 29, 2026 · Create and manage records

Stripe instructs callers to send an idempotency key when creating, updating or deleting custom object records. Retrying a deletion with the same key returns the original response, while new requests for the permanently deleted record return `not_found`.

- Direct requests require `Stripe-Version` of `2026-10-28.preview` or later. Except for deletion, also send `Stripe-Custom-Object-Versions` or the request fails with `version_required`. On retry, reuse the key and identical parameters and preserve the requested object's definition version if originally supplied.
- In the generated Node.js SDK, set `apiVersion` on every call and pass `{}` before request options for `retrieve`, `list` and `del`. The SDK reuses its key for automatic retries. For application-managed retries, supply the same `idempotencyKey` on the initial call and every retry.

On November 7, 2026, Stripe warned that Create lacked idempotency support and retries could duplicate records. The SDK example set the API version on the client and disabled configurable retries, though one retry remained possible after certain closed-connection errors (lines 110–120, 142–145). On December 29, 2026, Stripe directs callers to key Create, Update and Delete, explains Delete replay and specifies per-call SDK version options (lines 105, 115–125, 146–151). Both captures retain the same API version floor and deletion exception for the definition header (line 24 in both).

Evidence — [[raw/stripe-custom-objects-records-2026-12-29|Create and manage records, December 29]] · Headers, line 24. Delete a record, line 105. Use the generated SDK, lines 115–146. Idempotency and retries, line 151.

Related — [[stripe]] · [[stripe-custom-objects]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-custom-objects-records-2026-12-29|December 29, 2026 · Create and manage records]]

- [[raw/stripe-custom-objects-records-2026-11-07|Create and manage custom object records guide]]
