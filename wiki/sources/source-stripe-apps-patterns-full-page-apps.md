---
title: "Stripe — Full-page apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/full-page-apps"
raw_files:
  - "stripe-stripe-apps-patterns-full-page-apps-2026-12-29.md"
  - "stripe-stripe-apps-patterns-full-page-apps-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Full-page apps

Build a full-page Stripe Dashboard app with URL-driven tabs, overview charts and list-to-detail navigation. Use `FullPageView` for custom layouts, `ListPage` as the root of a dedicated list view and `DetailPage` as the root of a detail route.

- The general prerequisites are a new or existing app, `@stripe/ui-extension-sdk` version `9.2.1` or later, the latest Stripe Apps CLI plugin and a `stripe.dashboard.fullpage` viewport in `stripe-app.json`. Review and download the example app and review the routing guide (L13–20, L43–60). The December 29, 2026 guide Upgrade Stripe's UI extension SDK documents the stable `ListPage` import from `@stripe/ui-extension-sdk/ui` and the addition of `search`, `filters`, `sort` and `rowConfig` in `9.5.0` (L34, L46–49).
- For `ListPage`, implement search, filtering, sorting and pagination in the app, pass the resulting rows to the component and configure row links for details. For a table within a tab, use `DataTable` with `navigateToAppRoute` in `onRowClick` and adapt `emptyMessage` when filters are active (L168–179, L196–207).
- Keep loading indicators inside tabs. Use a breadcrumb to return from the separate detail route, where the tab bar is hidden. For creation and editing, the guide recommends a `FocusView` drawer and a pending save button (L164, L212–245).

On November 7, 2026, the guide instructed every full-page app to use `FullPageView`, wrapped the customer detail route in it and illustrated lists with `DataTable` (L34, L69–80, L173–201). On December 29, 2026, it limited that wrapper guidance to custom layouts, distinguished dedicated `ListPage` views from embedded tables and explicitly required `DetailPage` at the route root (L34, L69–76, L168–179, L212). The navigation examples switched from positional arguments to an object containing `key` and `params`, and the breadcrumb example dropped the customer-name label (November 7 L104, L190, L219–222, December 29 L100, L196, L225–227). The guide does not announce an API compatibility change.

Evidence — [[raw/stripe-stripe-apps-patterns-full-page-apps-2026-12-29|Full-page apps, December 29]] · Set up your full-page view (L34–60), Build a list view and Display a table within a tab (L166–207), Build a detail view (L209–239).

Related December 29 guidance — [[source-stripe-apps-upgrade-stripes-ui-extension-sdk#December 29, 2026 · Upgrade Stripe's UI extension SDK|Upgrade Stripe's UI extension SDK]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide described how to build a full-page Dashboard view with URL-driven tabs, an overview, a customer list, separate detail routes and drawers for creating or editing items.

## Key takeaways and detail locators

- The guide required a new or existing app, `@stripe/ui-extension-sdk` version `9.2.1` or later, the latest Stripe Apps CLI plugin and a `stripe.dashboard.fullpage` viewport in `stripe-app.json`. It also directed developers to review and download the example app and review the routing guide. `FullPageView` wrapped the page content and rendered the app header (L13–20, L34–60).
- The guide recommended distinct workflow tabs, an overview before detailed information, familiar Dashboard navigation and links to other app views where applicable (L24–29).
- The example mapped `/:tabId?` to the home view and `/customers/:id` to customer details. `useAppRoute()` supplied the selected tab, with Overview as the default at `/`. Changing tabs called `navigateToAppRoute`, supporting direct links and browser history. The guide referred readers elsewhere for `redirectOnNotFound` without specifying unmatched-route behavior (L64–119).
- The overview example used `OverviewPage` for two columns of charts. The guide recommended keeping loading indicators inside each tab so the tab bar remained usable (L124–168).
- Selecting a `DataTable` row opened the corresponding customer detail route. The example used a fixed “No customers yet.” message with an Add customer action. For lists with filters, the guide separately recommended changing the message according to whether filters were active (L173–201).
- The separate `DetailPage` route hid the tab bar. A breadcrumb built with `createAppRoute` returned users to the Customers tab (L206–234).
- The guide recommended a `FocusView` drawer for creation and editing. The example marked the button as pending during a save, closed the drawer after `saveItem()` resolved and cleared the pending state in `finally`. It showed no save-error recovery (L238–268).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-full-page-apps-2026-12-29|December 29, 2026 · Full-page apps]]

- [[raw/stripe-stripe-apps-patterns-full-page-apps-2026-11-07|stripe-apps/patterns/full-page-apps · 2026-11-07]]
