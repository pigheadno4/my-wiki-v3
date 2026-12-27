---
title: "Stripe — Apps Dashboard viewports reference"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/viewports"
raw_files:
  - "stripe-stripe-apps-reference-viewports-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps reference mapped Dashboard viewports to pages, URLs and object types. It described how the drawer selected a view and when a page-specific view could receive Stripe object context.

## Key takeaways and detail locators

- The viewport table listed `charge` and `payment_intent` as possible object types for `stripe.dashboard.payment.detail`. Other detail viewports mapped to `customer`, `invoice`, `product`, `subscription`, `payment_link` and `shipping_rate`. The listed list and overview pages had `null` object context (L9, L13–36).
- The reference also listed `null` for the default drawer, full-page app, onboarding and settings viewports. `stripe.dashboard.fullpage` supported a custom Dashboard page at `dashboard.stripe.com/app/:app_id` with internal URL paths. The onboarding dialog used `OnboardingView` as its root (L11, L37–40).
- A matching page-specific drawer view took precedence over `stripe.dashboard.drawer.default`. The default view received no `objectContext` data. To access the displayed invoice’s ID through page context, the app needed a `stripe.dashboard.invoice.detail` view (L48, L81–87).
- Without a matching page-specific view or an app-defined default, the drawer displayed generic guidance on accessing the app (L89). In the first manifest example, `CustomerView` appeared on customer details and `EverywhereElseView` appeared elsewhere (L50–79). In the second, only customer and product detail views were registered. The homepage showed links to Customers and Products, and the Customers page prompted the user to select a customer (L91–120).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-reference-viewports-2026-11-07|stripe-apps/reference/viewports · 2026-11-07]]
