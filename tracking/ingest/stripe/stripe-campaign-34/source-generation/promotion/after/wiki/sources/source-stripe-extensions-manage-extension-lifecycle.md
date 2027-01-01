---
title: "Stripe — Deprecate and archive extensions"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/manage-extension-lifecycle"
raw_files:
  - "stripe-extensions-manage-extension-lifecycle-2026-11-07.md"
tags: [stripe, extensions, stripe-apps, lifecycle, versioning]
---

## November 2026 managing the Stripe extension lifecycle

The November 7 [[stripe]] guide covers one extension version or the entire extension in a [[stripe-apps|Stripe App]]. While deprecation is scheduled but unapplied, new activations and existing runs continue. Stripe processes changes during the selected hour, potentially after the hour starts. Applied deprecation blocks new activation and leaves existing activations running. Stripe notifies affected users when deprecation takes effect and sends reminders before archival (raw lines 5–29).

### Archive timing and fallback compatibility

Managing one version leaves other versions available. Whole-extension deprecation blocks new activations across versions and prevents version uploads until the extension is reactivated. Whole-extension archival stops running versions and applies extension-point fallback behavior. Schedule archival at least 60 days after deprecation (raw lines 31–55 and 57–84).

At single-version archival, Stripe moves activated users to a compatible fallback version if selected. It must be active, share the extension, semantic major version and configuration schema, and be available in every distribution channel of the archived version. Archiving with no fallback stops the activated extension, and the extension point's fallback behavior applies (raw lines 15–27 and 43–55).

### Edit, stop, reactivate or unarchive

Before scheduled deprecation takes effect, edit the schedule or stop it. Stopping also removes planned archival. Reactivating a deprecated version restores new activation and cancels that version's planned archival. Reactivating an archived version restores availability without reversing all past effects (raw lines 86–92).

Whole-extension reactivation can resume uploads while leaving existing versions deprecated or archived. Otherwise it restores states of versions affected by the whole-extension deprecation. Versions deprecated separately stay deprecated. Unarchive alone returns the extension to deprecated status, with new activations and uploads still blocked until reactivation (raw lines 90–96).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-extensions-how-extensions-work#November 2026 Stripe extension lifecycle and implementation|General extension lifecycle]]
- [[source-stripe-api-apps-installs-object#Granted access and pending authorization|Separate App Install API resource]]

## Raw Sources

- [[raw/stripe-extensions-manage-extension-lifecycle-2026-11-07|November 2026 capture]]
