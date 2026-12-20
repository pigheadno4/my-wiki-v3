---
title: "Stripe — How extensions work"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/how-extensions-work"
raw_files:
  - "stripe-extensions-how-extensions-work-2026-11-07.md"
tags: [stripe, extensions, stripe-apps, billing, workflows]
---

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

- [[raw/stripe-extensions-how-extensions-work-2026-11-07|November 2026 capture]]
