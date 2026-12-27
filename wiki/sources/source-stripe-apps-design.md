---
title: "Stripe — Design your app"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/design"
raw_files:
  - "stripe-stripe-apps-design-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps design guide described how to choose Dashboard surfaces, apply branding and structure UI extensions around a required `ContextView` entry point for each supported viewport.

## Key takeaways and detail locators

- The guide limited custom styling and element colors for consistency and accessibility. The app indicator could use any color through `ContextView`’s `brandColor` and `brandIcon` props. The guide referred developers to the app manifest reference for the dock icon. (L19–25, L80)
- A surface was a viewport corresponding to a Dashboard page. On details pages, accessing the current object through the UI extensions SDK required permission. The guide recommended list pages only for features independent of a specific object and Home only for relevant business overviews. (L47–65)
- Every component required a view root. `ContextView` and `SettingsView` served as roots. Each supported viewport required at least one `ContextView` as its initial view, displaying the app alongside Stripe content in a drawer. `SettingsView` provided custom settings on the app’s configuration page. (L92–105, L134)
- The guide recommended defaulting to `ContextView` and opening `FocusView` from it for tasks that needed uninterrupted attention or a wider layout. The `FocusView` backdrop blocked interaction with the page behind the drawer. (L112–127)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-design-2026-11-07|stripe-apps/design · 2026-11-07]]

## Related raw API references

- [[raw/stripe-stripe-apps-patterns-2026-11-07|stripe-apps/patterns · 2026-11-07]] — Stripe Apps design patterns for Dashboard layouts, onboarding including Stripe settings for back-end only apps, user actions and status displays.
