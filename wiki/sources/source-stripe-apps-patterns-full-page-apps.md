---
title: "Stripe — Full-page apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/full-page-apps"
raw_files:
  - "stripe-stripe-apps-patterns-full-page-apps-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-patterns-full-page-apps-2026-11-07|stripe-apps/patterns/full-page-apps · 2026-11-07]]
