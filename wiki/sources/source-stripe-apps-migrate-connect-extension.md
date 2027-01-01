---
title: "Stripe — Migrate a Connect extension to Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/migrate-connect-extension"
raw_files:
  - "stripe-stripe-apps-migrate-connect-extension-2026-12-29.md"
  - "stripe-stripe-apps-migrate-connect-extension-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Migrate a Connect extension to Stripe Apps

Uploading and publishing a Stripe App on the legacy Connect extension owner’s account enables migration and prompts existing users to reauthorize permissions in the Dashboard. To avoid migration prompts, upload and publish on a separate account.

- Stripe recommends testing on a separate account with a separate backend instance. App IDs are globally unique, so use a different test ID and upload the final ID to the owning account after testing.
- Include all necessary manifest permissions before migrating users. Authorization replaces the extension’s unrestricted grant. Marketplace listing requires App Review, and website onboarding through legacy Connect OAuth can continue unless you disable that route.

On November 7, 2026, the optional Dashboard UI step linked to component development (L81–86). On December 29, 2026, it also described an optional full-page view that users open from the Dashboard’s left navigation (L81–86). Account selection, permission replacement and onboarding instructions were unchanged in both captures (L55–62, L106, L123–134).

Evidence — [[raw/stripe-stripe-apps-migrate-connect-extension-2026-12-29|Migrate a Connect extension to Stripe Apps, December 29]] · L55–62, L71–75, L81–86, L90–106, L121–134

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how owners of legacy Connect extensions could migrate to Stripe Apps, replace existing permission grants and manage onboarding. Stripe Apps had become the preferred integration route in 2022. New Connect extensions could no longer be created. The guide said deprecated legacy extensions would continue working for the time being, ongoing support was not guaranteed, and new features were unavailable to legacy extensions.

## Key takeaways and detail locators

- Legacy extensions were no longer discoverable through the Partner Directory or the App Marketplace. Stripe Apps offered granular permissions and optional interactive Dashboard components. (L9–30, L42–51, L81–86)
- Stripe recommended testing and uploading through a separate account with a separate backend instance to protect the live extension. Globally unique app IDs required a different ID for the test account. After testing, developers were to upload the app with its final ID to the extension owner’s account and publish there. (L71–75)
- Uploading and publishing on the owning account enabled migration and prompted existing users through a badge in extension settings. Users had to reauthorize permissions in the Dashboard before using the app. Avoiding migration prompts required uploading and publishing on a separate account. An unrelated app could not share the extension’s account. (L55–62, L127)
- Developers making backend API calls on users’ behalf had to choose an authentication type. The guide described `platform` or `oauth` as requiring minimal changes for most legacy extensions. After upload, the Permission Migration Tool could recommend missing manifest permissions based on recent account requests. (L88–104)
- User authorization replaced the extension’s unrestricted read/write grant. To prevent permission-related interruptions, developers had to include all necessary permissions in the manifest before migrating existing users. (L106)
- Marketplace listing required passing App Review. If developers supplied test credentials, the test account needed access to the installation flow. New users could still join the legacy extension through Connect OAuth on the developer’s website. To stop that onboarding route after migration, developers could remove OAuth callbacks and redirect the **Connect with Stripe** button to the Marketplace listing. (L112–134)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-migrate-connect-extension-2026-12-29|December 29, 2026 · Migrate a Connect extension to Stripe Apps]]

- [[raw/stripe-stripe-apps-migrate-connect-extension-2026-11-07|stripe-apps/migrate-connect-extension · 2026-11-07]]
