---
title: "Stripe Billing — Create a prorations extension with a script"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/scripts/build-prorations-extension"
raw_files:
  - "stripe-extensions-scripts-build-prorations-extension-2026-11-07.md"
tags: [stripe, billing, prorations, extensions, stripe-apps]
---

## November 2026 building a Billing proration extension

The November 7 [[stripe]] private-preview guide packages a `billing.prorations` TypeScript extension in a [[stripe-apps|Stripe App]] for Stripe's managed runtime. It lists a logged-in CLI 1.52.0+, Apps plugin 1.19.0+, Generate plugin 0.11.5+, Node 22+ and pnpm 10, with pnpm 11 unsupported. Start in a sandbox if available. For migrated projects, `stripe-app.yaml` is authoritative. The generator adds the proration script and starter tests (raw lines 9–35 and 55–119).

### Script and generated configuration

The script conforms to the extension-point interface. Its request, execution context and config are passed by value. The `Config` interface and TSDoc annotations generate the installer's Dashboard schema during build or upload. Change the interface to regenerate that schema. Local build and test are optional. The displayed script contains an empty placeholder result, and the starter test checks for presence of the result and items. It does not test a numerical proration calculation (raw lines 149–207 and 243–310).

### Factor and period validation

Keep the original factor sign, positive for debits and negative for credits, and preserve the service period's end date in the invoice line item period. Keep factor magnitude consistent with the line-item period divided by the applicable basis period. The guide's backdated switch to a daily price illustrates an original factor greater than one (raw lines 351–362).

### Upload, install, activate and observe

Stripe builds on upload. Install after approval, then activate through Billing customizations. The guide describes installing a live upload in any sandbox and installing a sandbox upload in its originating sandbox or live mode. A different sandbox requires its own upload. An extension version update also requires an app version update (raw lines 302–349 and 364–378).

An uncaught throw halts the script. See the separate prorations reference for Billing operation-level fallback. Use Workbench for inputs, outputs and errors; the guide links `v2.extend.extension_run.failed` at `2026-07-29.preview`. The managed runtime restricts ordinary network APIs, embedded secrets and third-party dependencies. The build guide lists `endpointFetch()` in its general runtime section. The [[source-stripe-extensions-how-extensions-work#Implementation and authentication|extension-point implementation guide]] specifies that Billing points, including prorations, do not permit external calls (prorations guide raw lines 380–405; implementation guide raw lines 40–68).

## Related Pages

- [[stripe-billing-scripts#Authoring and configuration|Billing script authoring]]
- [[source-stripe-billing-scripts-author-your-own#Build, activate and switch versions|Build, activate and switch versions]]
- [[source-stripe-billing-scripts-prorations#Factor calculation and validation|Proration factor calculation and validation]]
- [[source-stripe-extensions-scripts-define-config-and-schemas#November 2026 extension configuration and action schemas|Extension configuration and schemas]]

## Raw Sources

- [[raw/stripe-extensions-scripts-build-prorations-extension-2026-11-07|November 2026 capture]]
