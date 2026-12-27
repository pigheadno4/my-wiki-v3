---
title: "Stripe — Migrate a Connect extension to Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/migrate-connect-extension"
raw_files:
  - "stripe-stripe-apps-migrate-connect-extension-2026-11-07.md"
tags: [stripe, apps]
---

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

- [[raw/stripe-stripe-apps-migrate-connect-extension-2026-11-07|stripe-apps/migrate-connect-extension · 2026-11-07]]
