---
title: "Stripe — How extensions work"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/how-extensions-work"
raw_files:
  - "stripe-extensions-how-extensions-work-2026-12-29.md"
  - "stripe-extensions-how-extensions-work-2026-11-07.md"
tags: [stripe, extensions, stripe-apps, billing, workflows]
---

## December 29, 2026 · How extensions work

Stripe invokes an activated extension when it reaches the designated extension point. Choose a supported implementation that meets the point’s input and output requirements, then package the extension in a Stripe App.

- Billing scripts run in Stripe’s managed TypeScript runtime without external API calls. Workflows custom action scripts can use `endpointFetch()` with declared endpoints and Secret Store authentication. Where remote functions are supported, you host the endpoint, verify Stripe’s signature, manage outbound authentication and meet the point’s timeout.
- Declare the required permissions and upload the app through the Stripe CLI. The installer grants permissions and the app user activates the extension. Connected accounts must configure it independently in their installed apps.

On November 7, 2026, the proration example described replacing default logic and returning an amount. On December 29, 2026, it describes Stripe using the script’s result in its calculation (line 11 in both captures). December adds invoice item examples for skipping selected partial-period prorations and omitting exactly zero-quantity metered items (November lines 76–77, December lines 76–79). Both captures say console methods produce no output and direct readers to Workbench. December clarifies that linting warns without failing the build (November lines 86–93, December lines 88–98).

Evidence — [[raw/stripe-extensions-how-extensions-work-2026-12-29|How extensions work, December 29]] · December 29, 2026, lines 11, 17–34, 40–52, 65–68, 76–79, 86–100 and 102–147.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe extension lifecycle and implementation

The November 7 [[stripe]] guide defines extension points as places in a Stripe product that invoke custom logic. Each point defines input, output and permitted implementation types. [[stripe-apps|Stripe Apps]] handle installation, permissions and distribution, and can package several extensions and custom objects. The installer grants the declared permissions. A platform's extension configuration does not apply to connected accounts, which configure extensions independently in their own installed apps (raw lines 9–38 and 122–128).

### Implementation and authentication

- **Scripts:** TypeScript runs on Stripe's managed runtime. Billing extension points such as customer balance, item handling and prorations prohibit external API calls. Workflows custom action scripts can call declared endpoints with `endpointFetch()` and Secret Store-backed authentication. The managed runtime restricts ordinary network APIs, code evaluation, timers, embedded secrets and third-party dependencies. Workbench shows run details in place of console output (raw lines 40–68 and 84–97).
- **Remote functions:** The implementer hosts an HTTP endpoint, verifies Stripe's incoming signature and manages outbound authentication. Each point sets its own timeout; the guide gives 20 seconds for a custom action (raw lines 99–116).
- **UI extensions:** React components render in the Stripe Dashboard (raw lines 118–120).

### Activation and version lifecycle

Build and upload the app before installing and activating its extensions. Stripe invokes the active extension when it reaches the point. Deprecation blocks new activation of a version, and existing activations continue. Archival moves activations to a compatible version or prevents invocation when none is defined. Deactivation leaves the extension installed but stops invocation. Uninstall removes the app and its extensions (raw lines 130–144).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[stripe-billing-scripts#Script application and scope|Billing script scope]]
- [[source-stripe-extensions-manage-extension-lifecycle#November 2026 managing the Stripe extension lifecycle|Manage extension versions and activation]]
- [[source-stripe-extensions-custom-actions-how-custom-actions-work#November 2026 Stripe Workflows custom action contract|Workflows custom action contract]]
- [[source-stripe-building-extensions#Deprecation and migration route|Separate legacy Connect OAuth extension guidance]]

## Raw Sources

- [[raw/stripe-extensions-how-extensions-work-2026-12-29|December 29, 2026 · How extensions work]]

- [[raw/stripe-extensions-how-extensions-work-2026-11-07|November 2026 capture]]
