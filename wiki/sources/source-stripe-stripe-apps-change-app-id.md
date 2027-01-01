---
title: "Stripe — Change your app's ID"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-apps]
canonical_url: "https://docs.stripe.com/stripe-apps/change-app-id"
raw_files:
  - "stripe-stripe-apps-change-app-id-2026-12-29.md"
---

## December 29, 2026 · Change your app's ID

The December 29, 2026 Stripe Apps guide explains how to change an existing app’s human-readable `public_id` from its owning account through the Dashboard or Stripe Apps CLI when ID changes are enabled for that app. The change takes effect immediately and preserves the app’s internal identity, Marketplace listing ID and installed versions.

- For a display-name change alone, update the manifest’s `name` and upload a new version. Before changing `public_id`, finish or cancel uploads. Stripe’s check sees only uploads it has received.
- A new ID can contain up to 64 lowercase letters, numbers, dots, underscores or hyphens and must start and end with a letter or number. Another app’s current and previous IDs are unavailable. Case-only changes are refused. The normal limit is five distinct IDs including the initial one. Previous IDs remain reserved aliases. Switching back consumes no additional slot and permits previously assigned IDs with uppercase letters or a trailing dot, underscore or hyphen. Other rules still apply.
- For OAuth, register the requested ID’s sandbox and live redirect URLs before changing it. Retain old registrations while installed builds use them. Use the same ID and redirect URL when starting authorization and exchanging the code. Test supported builds before release. A flow started on an old build might not finish on a new one.
- Dashboard changes leave the local manifest untouched. Apps plugin 1.29.0 or later synchronizes `id` with `stripe apps update-public-id` or before upload. Commit the updated manifest. The next upload must submit the current ID. Use plugin 1.25.0 or later for subsequent uploads of versioned custom objects. The older-plugin guard applies only when an existing versioned custom object group uses an earlier ID.
- Update hard-coded links, configuration and code while supporting older builds. Upload and release separately to distribute changes. Custom object definitions and version history persist. Back-end signature requests accept current and previous IDs for the same app without signing-secret migration.

Evidence — [[raw/stripe-stripe-apps-change-app-id-2026-12-29|Change your app's ID, December 29]] · December 29, 2026 capture, lines 7–17 for identity and display name, 19–28 for prerequisites, 30–40 for ID rules, 42–65 for Dashboard and CLI procedures, 67–76 for compatibility and uploads, 78–87 for OAuth, 89–101 for switching back, 103–125 for API errors and ID-change enablement, 127–141 for upload recovery and 143–147 for account selection and uncertain outcomes.

## Related

[[stripe]] · [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-change-app-id-2026-12-29|December 29, 2026 · Change your app's ID]]

