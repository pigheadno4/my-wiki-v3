---
title: "Stripe Billing — Create a prorations extension with a script"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/scripts/build-prorations-extension"
raw_files:
  - "stripe-extensions-scripts-build-prorations-extension-2026-12-29.md"
  - "stripe-extensions-scripts-build-prorations-extension-2026-11-07.md"
tags: [stripe, billing, prorations, extensions, stripe-apps]
---

## December 29, 2026 · Create a prorations extension with a script

Customize how Stripe Billing prorates mid-cycle subscription changes by packaging a TypeScript `billing.prorations` script in a Stripe App. Request private preview access for proration calculations, then generate the extension, implement its methods, upload the app and activate the installed extension in Billing customizations.

- Use a logged-in Stripe CLI 1.52.0+, Apps plugin 1.19.0+, Generate plugin 0.11.5+, Node.js 22+ and pnpm 10+. Stripe recommends a sandbox. Migrate apps created with `stripe apps create` first and use `stripe-app.yaml` as the authoritative manifest.
- Wait for review even for sandbox testing. Live installation requires production approval. For your own private app, the App Install API targets the newest processed upload. Match `private_test` or `private_live` to the API key mode. The same review requirements apply through the Dashboard and API.

On November 7, 2026, the guide required extensions private preview access, excluded pnpm 11 and said the app ID could not change after first upload (lines 11–13, 29–35, 66). On December 29, 2026, it limits the signup form to proration calculations, exempts public preview points from signup, lists pnpm 10 or later and permits changing a globally unique app ID after upload (lines 11–13, 29–35, 66). The December guide clarifies review and adds private API installation instructions (November lines 364–378, December lines 253–275). It omits November’s detailed factor and period rules without establishing that those rules changed (November lines 351–362, December lines 251–253).

Evidence — [[raw/stripe-extensions-scripts-build-prorations-extension-2026-12-29|Create a prorations extension with a script, December 29]] · December 29, 2026, lines 9–35, 66, 93–125, 155–194, 243–275 and 277–303.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-extensions-scripts-build-prorations-extension-2026-12-29|December 29, 2026 · Create a prorations extension with a script]]

- [[raw/stripe-extensions-scripts-build-prorations-extension-2026-11-07|November 2026 capture]]
