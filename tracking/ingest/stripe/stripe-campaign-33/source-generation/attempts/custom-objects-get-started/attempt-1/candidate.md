---
title: "Get Started with Stripe Custom Objects"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/get-started"
raw_files:
  - "stripe-custom-objects-get-started-2026-11-07.md"
tags: [stripe, custom-objects, stripe-apps, stripe-cli, private-preview]
---

## November 2026 Stripe custom objects getting started

The November 7 [[stripe|Stripe]] sandbox walkthrough uses a private-preview account, Node.js 22 or later, pnpm 10, Stripe CLI 1.52.1 or later, Apps plugin 1.22.0 or later and Generate plugin 0.12.0 or later. The CLI login and `STRIPE_SECRET_KEY` need to refer to the same sandbox. The guide calls for a restricted key with Write access to **Extend** → **Object Records** for record requests. Explicitly set API version `2026-10-28.preview` or later on each request: `Stripe-Version` for REST, `--stripe-version` for CLI, and `apiVersion` on the generated SDK client. [Sandbox and version prerequisites](../../raw/stripe-custom-objects-get-started-2026-11-07.md#L11-L38)

### Define and upload

Generate the Stripe app and TypeScript custom-object definition. The generated app has `custom-objects/`, `ui/`, and a `stripe-app.yaml` manifest. The custom-object command also adds a starter test and registers the object in that manifest. Choose the app ID before upload because it becomes fixed. Each definition requires exactly one `@primaryField`. The first upload publishes definition version 0.0.1 and creates the endpoints. The upload continues processing after command exit. Use `--wait`, or wait and retry a lookup if you cannot yet see the definition or receive `not_found`. The explicit API version is also required for the CLI definition listing. [Generation](../../raw/stripe-custom-objects-get-started-2026-11-07.md#L40-L87) · [Upload and listing](../../raw/stripe-custom-objects-get-started-2026-11-07.md#L89-L107)

### Create and verify a record

The create, retrieve, update, list and search requests carry `Stripe-Custom-Object-Versions` alongside the API version, for example `support_tickets@0.0.1`. Use a customer reference from the same sandbox in the sample. A new record response contains its `objrec_` ID. Generate the typed Node.js SDK from the definition and pass the definition-version header in request options. The SDK exposes the example object with camelCase `supportTickets`. During preview the built-in Dashboard **More** → **Custom objects** view is read-only. Writes go through the API or generated SDK. [REST and SDK fixtures](../../raw/stripe-custom-objects-get-started-2026-11-07.md#L109-L168) · [Dashboard scope](../../raw/stripe-custom-objects-get-started-2026-11-07.md#L170-L172)

Create does not support idempotency keys. Although the example sets `maxNetworkRetries: 0` to disable configurable retries, the SDK can still retry once for certain closed-connection errors. The guide suggests storing your own identifier in a field to reconcile an uncertain result because retrying can duplicate creation. [Create retry scope](../../raw/stripe-custom-objects-get-started-2026-11-07.md#L139-L168)

## Related Pages

- [[stripe-apps#Application Model]]
- [[stripe-cli]]
- [[source-stripe-custom-objects-define#November 2026 defining Stripe custom objects]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]

## Raw Sources

- [[raw/stripe-custom-objects-get-started-2026-11-07|Custom objects getting started guide]]
