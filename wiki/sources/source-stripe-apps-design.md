---
title: "Stripe — Design your app"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/design"
raw_files:
  - "stripe-stripe-apps-design-2026-12-29.md"
  - "stripe-stripe-apps-design-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Design your app

Design a Stripe Dashboard UI extension in a drawer for existing Stripe workflows, on its own full page for independent workflows, or both. Choose the root component for each placement and route.

- Use `ContextView` for each drawer view. `stripe.dashboard.drawer.default` covers pages without a page-specific view from your app. SDK access to the current details-page object requires permission. Reserve drawer views on list pages for object-independent features and Home for relevant business overviews.
- Use `FullPageView` for custom full-page layouts and routing to map URLs to views. Dedicated lists use `ListPage` as their root, and `DetailPage` roots its own route. Neither belongs inside `FullPageView` (December 29, 2026, Design your app L111–115, Component hierarchy constraints L42, Full-page apps L170). Open `FocusView` from a `ContextView` or full-page app for focused tasks. Its backdrop blocks interaction with the rest of the page.
- Custom styling and colors are limited for accessibility and consistency. The drawer indicator allows any color through `ContextView`’s `brandColor` and uses `brandIcon`. The full-page header uses the manifest’s `name` and `icon`.

On November 7, 2026, the guide required an initial `ContextView` per viewport and described opening `FocusView` from it (L92–112). On December 29, 2026, it scopes `ContextView` to drawer views, documents the default drawer fallback and adds full-page routing, the `DetailPage` exception and a full-page launch path for `FocusView` (L25–29, L49–54, L92–115). The December 29, 2026 Component hierarchy constraints L42 and Full-page apps L170 clarify that dedicated `ListPage` views also require their own root outside `FullPageView`. Object access still requires permission and the drawer indicator retains its color exception (November 7 L19–25, L51, December 29 L33, L138–144).

Evidence — [[raw/stripe-stripe-apps-design-2026-12-29|Design your app, December 29]] · Choose where your app appears L11–54, Types of views L79–126, Brand expression and custom styling L134–149

Related December 29 guidance — [[source-stripe-apps-component-hierarchy-constraints#December 29, 2026 · Component hierarchy constraints|Component hierarchy constraints]] · [[source-stripe-apps-patterns-full-page-apps#December 29, 2026 · Full-page apps|Full-page apps]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-design-2026-12-29|December 29, 2026 · Design your app]]

- [[raw/stripe-stripe-apps-design-2026-11-07|stripe-apps/design · 2026-11-07]]

## Related raw API references

- [[raw/stripe-stripe-apps-patterns-2026-11-07|stripe-apps/patterns · 2026-11-07]] — Stripe Apps design patterns for Dashboard layouts, onboarding including Stripe settings for back-end only apps, user actions and status displays.
