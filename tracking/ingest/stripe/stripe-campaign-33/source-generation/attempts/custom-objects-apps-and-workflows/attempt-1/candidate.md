---
title: "Stripe Custom Objects in Apps and Workflows"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/apps-and-workflows"
raw_files:
  - "stripe-custom-objects-apps-and-workflows-2026-11-07.md"
tags: [stripe, custom-objects, stripe-apps, workflows, private-preview]
---

## November 2026 Stripe custom objects in apps and workflows

The November 7 [[stripe|Stripe]] guide describes React UI extensions that read or write custom object records as full-page apps or Dashboard drawers. A full-page app requires `@stripe/ui-extension-sdk` 9.2.1 or later and can use the `stripe.dashboard.fullpage` viewport. During private preview, use a private app installed in your own account. Its UI needs no custom-object permission in the manifest. Stripe's native Custom objects pages are read-only and have no extension viewport. Requests from UI running in local `stripe apps start` get HTTP 403 in this preview, so test the installed version. [UI setup](../../raw/stripe-custom-objects-apps-and-workflows-2026-11-07.md#L11-L39) · [Preview conditions](../../raw/stripe-custom-objects-apps-and-workflows-2026-11-07.md#L105-L112)

### Read and write from Dashboard UI

Call `/v2/extend/objects/<plural_name>` using the UI extension SDK's `createHttpClient()` and `makeRequest()`. Standard Stripe SDKs lack these endpoints. Use `AUTHORIZATION_VALUE` with the signed-in team member's Dashboard session. Send `Stripe-Version` on every request, including delete. Send `Stripe-Custom-Object-Versions` on all record requests except delete. The fixture uses `2026-10-28.preview` and `support_tickets@0.0.1`. Omitted fields keep their values in an update. `makeRequest()` resolves on error responses, so check `getStatusCode()` before using the body. After a write, show the returned record or retrieve by ID because search can lag. [UI example and status checks](../../raw/stripe-custom-objects-apps-and-workflows-2026-11-07.md#L50-L103) · [Records header and Delete contract](../../raw/stripe-custom-objects-records-2026-11-07.md#L22-L24) · [Delete example](../../raw/stripe-custom-objects-records-2026-11-07.md#L98-L105)

### Workflow triggers, steps and versions

- Create or update records from steps, or trigger a workflow when a record of the selected definition is created or updated. Conditions may read the record's current fields. A typed `Ref<PaymentIntent>` provides the referenced resource to later steps; a plain string ID lacks that behavior.
- All custom object steps and triggers from one app share the latest version selected when the first such step or trigger was added. Publishing a new definition version leaves that pin in place. To repin, remove every such step and trigger from the app, then add them again.
- An update-triggered workflow runs on every update while the conditions match, including when the update leaves the condition's field unchanged. Design repeat-safe steps.
- Preview Workflows lack a custom-object search or filtering step. A deletion-triggered run is blocked because it cannot retrieve the deleted record, as is a run whose record is deleted before retrieval. Manual runs with custom-object steps fail with HTTP 403. The manual restriction leaves event-triggered runs unaffected. Currency fields appear as codes and monetary fields do not link amount and currency.

[Workflow behavior and preview limits](../../raw/stripe-custom-objects-apps-and-workflows-2026-11-07.md#L114-L132)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects#November 2026 Stripe custom objects overview]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-api-changelog#April 2026 preview Workflows API invocation]] — separately dated programmatic invocation release. The November custom-object guide gives its own manual and event-run scopes.

## Raw Sources

- [[raw/stripe-custom-objects-apps-and-workflows-2026-11-07|Custom objects in Stripe Apps and Workflows guide]]
