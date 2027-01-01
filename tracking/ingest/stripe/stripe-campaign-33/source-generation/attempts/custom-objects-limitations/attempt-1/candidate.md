---
title: "Stripe Custom Object Limits and Limitations"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/limitations"
raw_files:
  - "stripe-custom-objects-limitations-2026-11-07.md"
tags: [stripe, custom-objects, private-preview, limits]
---

## November 2026 Stripe custom object limits and limitations

The November 7 [[stripe|Stripe]] private-preview guide sets fixed quotas: 50 definitions per account, 100 fields per definition and 150 million records per definition. Requests above 1,048,576 bytes fail with `invalid_request_json_body`. The `fields` object permits 1,000 entries counting each field, array item and property inside a reference. Object API names allow 40 characters, field API and object display names 64, and definition descriptions 100. Display names count UTF-16 code units. Each endpoint's rate limit is shared across definitions. [Quotas](../../raw/stripe-custom-objects-limitations-2026-11-07.md#L9-L24)

### Account, record and data boundaries

Use a private app installed in the same account. Connect platforms cannot create or read records on connected accounts, organizations cannot share definitions across accounts, and public apps cannot use custom objects. The built-in Dashboard is read-only. Write through the API or generated SDK. Bulk writes and imports, Sigma, and Data Pipeline are unavailable. Permissions span all custom objects in the account and cannot be placed in custom roles. Stripe indexes every field and directs developers to keep sensitive data out. [Account and storage scope](../../raw/stripe-custom-objects-limitations-2026-11-07.md#L26-L32)

- **Create retries.** Create lacks idempotency-key support and retries can create duplicates. Use your own identifier to reconcile uncertain results. Search-before-create does not guarantee uniqueness because search is eventually consistent and writers can race.
- **Retained data.** Published definition versions cannot be retired. Removing an optional field retains stored values. Clear them through a version that declares the field or delete the records. Target existence is unchecked and target deletion leaves references in place.
- **Search consistency.** New or changed records can take up to 10 seconds to appear in search and recently deleted records may still appear. Only the first 1,024 characters of each string are searchable and returned by search. Retrieve by ID for full current state.

[Create, retention and search](../../raw/stripe-custom-objects-limitations-2026-11-07.md#L33-L36)

### Publication and Dashboard workarounds

Upload a new referenced definition before adding its dependent. For mutual references, add one optional reference in a later upload. Omit `custom_object_definitions.version` from `stripe-app.yaml` on the first upload. If an upload fails after Stripe accepts it, restore the manifest version to the latest published version and upload again to finish publication. The failed upload can leave a version unfinished or published in only some modes. New endpoints can return `not_found` for minutes after an upload. Dashboard lists can also take minutes after record writes. If search remains stale, the guide suggests updating the record to reindex it. [Upload and visibility](../../raw/stripe-custom-objects-limitations-2026-11-07.md#L38-L45)

Local `stripe apps start` UI requests return 403 for custom objects. Test through an installed app in a sandbox because legacy test mode lacks the Custom Objects Dashboard pages. Manual Workflows runs with custom-object steps fail with 403 and the restriction leaves event-triggered runs unaffected. A deletion-triggered run is blocked when it cannot retrieve the record. Dashboard monetary filters take minor units while display uses major units. Saved views using removed fields can error or ignore those settings, even though search can still match a removed field. [Dashboard and Workflows](../../raw/stripe-custom-objects-limitations-2026-11-07.md#L44-L48)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-custom-objects-search#November 2026 Stripe custom object Search v2]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]
- [[source-stripe-custom-objects-apps-and-workflows#November 2026 Stripe custom objects in apps and workflows]]

## Raw Sources

- [[raw/stripe-custom-objects-limitations-2026-11-07|Custom objects private-preview limits]]
