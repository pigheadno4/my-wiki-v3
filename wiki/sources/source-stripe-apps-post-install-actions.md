---
title: "Stripe — Enable post-install actions and configurations"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/post-install-actions"
raw_files:
  - "stripe-stripe-apps-post-install-actions-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide described how developers could configure the destination offered to users after installation. The documented actions gave users a way to continue setup without establishing that they had completed it.

## Key takeaways and detail locators

- The documented Marketplace workflow added `post_install_action` to the app manifest, configured the action, uploaded the app, created a new release and published it to the Marketplace (L25–52).
- With no configured action, the Dashboard offered to open the app. Apps with a `stripe.dashboard.fullpage` viewport opened at their base URL. Other apps opened an available drawer view or their settings page (L14–22, L64–69).
- Setting `post_install_action.type` to `fullpage` required a `stripe.dashboard.fullpage` viewport. Selecting **Continue** opened the base URL. The action could not target a specific route, so the guide recommended defining the landing view at the root or redirecting from there (L71–90).
- The `onboarding` type offered a flow for setup tasks immediately after installation and before app use (L19–22, L92–109).
- The `external` type displayed a button leading to the manifest’s configured URL. The destination included an `account_id` query parameter that the guide described as usable to identify the user (L111–139).
- The `settings` type required the app to contain a `SettingsView` component and displayed a button that took the user to that component (L142–161).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-post-install-actions-2026-11-07|stripe-apps/post-install-actions · 2026-11-07]]
