---
title: "Stripe — Lists for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/lists"
raw_files:
  - "stripe-stripe-apps-patterns-lists-2026-12-29.md"
  - "stripe-stripe-apps-patterns-lists-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Lists for Stripe Apps

For a dedicated collection screen in a Stripe app, render `ListPage` as the root component without wrapping it in `FullPageView`. Use `DataTable` for a table within a larger layout and `List` for compact collections.

- Start with a new or existing Stripe app and review the UI components. Choose based on available space, item attributes and user interactions.
- For `ListPage`, configure `rowConfig.hrefKey` for row links or `rowConfig.onPress` for activation. The guide links to instructions for connecting data, search, filtering, sorting, pagination and recovery from no results.
- For `DataTable` detail navigation, call `navigateToAppRoute` from `onRowClick`. Handle `List` presses with `onAction`. Custom drawer rows aren’t clickable, so add a link or button.

On November 7, 2026, Stripe recommended `DataTable` for full-page lists with several attributes per item (L9, L18–23, L38–40). On December 29, 2026, the guide distinguishes a dedicated `ListPage` root from a `DataTable` embedded in a larger layout and describes separate row interactions (L9–13, L26–28, L43–49). Compact drawer guidance remains the same (November 7 L27–32, December 29 L32–37).

Evidence — [[raw/stripe-stripe-apps-patterns-lists-2026-12-29|Lists for Stripe Apps, December 29]] · December 29, 2026, Choose a list component (L20–28), Display lists in drawer views (L30–37) and Display list views in full-page apps (L41–49).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide recommended `List` for compact drawer collections and `DataTable` for structured full-page lists. It treated these pairings as starting points and advised choosing either component according to available space, item attributes and user interactions.

## Key takeaways and detail locators

- In a drawer (`ContextView`), the guide recommended showing a few key attributes per item and using `List` with `onAction` to handle item presses. Custom list items offered more design control, but their rows weren’t clickable. The guide advised adding a link or button for interaction. (L18–23, L27–32)
- In a full-page app (`FullPageView`), `DataTable` supported configurable columns, row actions, pagination and batch selection. The guide recommended `List` for short, simple collections such as related items on an overview tab. (L20–23, L38)
- A full-page table could optionally open another app page, such as the selected item’s detail view, by calling `navigateToAppRoute` from `onRowClick`. The guide also linked to patterns for filtering rows and displaying an empty table. (L40)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-lists-2026-12-29|December 29, 2026 · Lists for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-lists-2026-11-07|stripe-apps/patterns/lists · 2026-11-07]]
