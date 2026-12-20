---
title: "Stripe Custom Object Schema Versioning"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/versioning"
raw_files:
  - "stripe-custom-objects-versioning-2026-11-07.md"
tags: [stripe, custom-objects, schema, api-versioning]
---

## November 2026 Stripe custom object schema versioning

The November 7 [[stripe|Stripe]] guide uses one semantic version for all custom object definitions in an app. A record is stored once independently of versions. Reads return only fields declared by the requested version, including `null` for declared but unset fields. Partial writes affect only included declared fields. Any undeclared write fails. Published versions remain readable and writable in the private preview. Removing a definition from a newer version leaves older published versions able to access it. [Storage and visibility](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L11-L19) · [Preview persistence](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L91-L96)

### Select a schema version

Include `Stripe-Custom-Object-Versions` for Create, Retrieve, Update, List and Search. The entry format is `<plural_name>@major.minor.patch`. Separate multiple objects with semicolons. The requested object must appear exactly once, and Stripe ignores other entries. Delete is exempt. Missing header or missing requested object returns HTTP 400 `version_required`. Malformed or duplicate entries return HTTP 400 `invalid_version`. A nonexistent version, or a version that lacks the requested object, returns HTTP 404 `not_found`. [Header and errors](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L21-L33)

### Publish schema changes

An app upload compares definitions with the published version in `stripe-app.yaml`, classifies changes, publishes the next forward-only version, then saves it in the manifest on success. Restricted changes fail even without records. Published preview versions cannot be unpublished, deprecated or retired. Publish a newer version to correct one. [Upload behavior](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L56-L64) · [Version lifecycle](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L91-L96)

| Change class | Examples listed by the guide |
| --- | --- |
| Patch | Change display name or description. |
| Minor | Add an optional field or definition, add or change defaults, loosen validators other than maximum lengths or item counts, or add an enum value. |
| Major | Remove an optional field or definition, remove a required field's default, or raise a maximum length or item count. |
| Restricted | Remove enum values, add a required field after first upload, remove a required field, change requiredness, tighten validation, change type, reference target or array status, or reuse a removed name. |

Changing a field's API name is treated as removing one field and adding another, with no data copied. A required field rename fails because removal is restricted. Change an optional field's type by adding a new optional field, explicitly copying values, then removing the old field. Changing a definition's API names makes it a separate definition. [Change rules](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L66-L89)

### SDK, events, Workflows and Dashboard

After publication, regenerate the SDK and update explicit version headers. To generate an earlier SDK, use an earlier app commit. Events carry neither definition version nor record data, so choose the version when retrieving the record. A workflow pins all custom object steps and triggers from the same app to the latest version at the time the first one is added. Repin by removing every such step and trigger and adding them again. Dashboard always shows the latest version. [Other version consumers](../../raw/stripe-custom-objects-versioning-2026-11-07.md#L98-L108)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects-define#November 2026 defining Stripe custom objects]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-custom-objects-events#November 2026 Stripe custom object thin events]]
- [[source-stripe-custom-objects-apps-and-workflows#November 2026 Stripe custom objects in apps and workflows]]

## Raw Sources

- [[raw/stripe-custom-objects-versioning-2026-11-07|Custom objects versioning guide]]
