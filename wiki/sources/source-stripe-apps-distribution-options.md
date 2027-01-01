---
title: "Stripe — Apps distribution options"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/distribution-options"
raw_files:
  - "stripe-stripe-apps-distribution-options-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how developers could distribute Stripe Apps publicly through the App Marketplace or privately to members of their Stripe account. It covered review, distribution changes, account limits and public app naming restrictions.

## Key takeaways and detail locators

- Marketplace publication required selecting a version, creating a listing, submitting the app for Stripe review and publishing it. Stripe supported only English-language listings at the time. Private sharing required selecting team-only access and a version to upload and make available. Team-only apps did not undergo review (L13–39).
- The `stripe apps set distribution public` and `stripe apps set distribution private` commands updated the manifest. Private was the default. Developers could change the setting before upload, and the new distribution took effect after upload (L43–57).
- Once an app was uploaded with public distribution, the same Stripe account could not set another app to public. A private app could become public only if the account had no other public apps. Publishing a previously team-only app on the Marketplace also required uninstalling it in live mode first (L41, L57).
- Beginning in September 2024, public app names could not contain “Stripe”, “app”, “free” or “paid”. The change did not affect previously uploaded or published versions. The CLI and Dashboard would still prompt for a rename when uploading a new public version with a restricted name, selecting a previous version with a restricted name for external testing or submitting a version with a restricted name to the Marketplace (L71–79).
- Developers could remove the restricted words from the manifest and upload a new version. For external testing or Marketplace distribution, they could select that version or another version without a restricted name (L81–83).

> [!warning] Contradiction
> The public manifest example used `Example App`, while the naming rule prohibited “app”. The guide did not explain whether capitalization mattered or whether the example complied (L59–73).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-distribution-options-2026-11-07|stripe-apps/distribution-options · 2026-11-07]]
