---
title: "Stripe — Navigate within the Dashboard using route descriptors"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/route-descriptors"
raw_files:
  - "stripe-stripe-apps-route-descriptors-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how UI Extensions SDK 9.2.0 or later supported context-preserving navigation between Dashboard pages and passing custom state across viewports.

## Key takeaways and detail locators

- A route descriptor identified a Dashboard page by `name` and optional resource `params`. Unlike a plain `href` string, it updated the URL and rendered the destination without a full-page reload, preserving test or live mode, the active account and the merchant’s session state. The guide also documented type-safe parameters (L9–22).
- Apps could supply a descriptor to the `href` prop of `Link` or `Button`, or call `navigateToDashboardRoute` in response to an event. The examples illustrated customer details and payments destinations (L24–89).
- Optional `envParams` carried custom key-value pairs to the destination view’s `environment.queryParams` without requiring external storage. In the `fullPage` example, `params` identified the app and tab, while `envParams` carried the source viewport and record ID (L92–112).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-route-descriptors-2026-11-07|stripe-apps/route-descriptors · 2026-11-07]]
