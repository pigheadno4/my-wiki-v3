---
title: "Stripe — Lists for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/lists"
raw_files:
  - "stripe-stripe-apps-patterns-lists-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-patterns-lists-2026-11-07|stripe-apps/patterns/lists · 2026-11-07]]
