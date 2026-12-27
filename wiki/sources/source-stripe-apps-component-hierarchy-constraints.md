---
title: "Stripe — Apps component hierarchy constraints"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/component-hierarchy-constraints"
raw_files:
  - "stripe-stripe-apps-component-hierarchy-constraints-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how the UI Extensions SDK validated parent and root component placement and how hierarchy violations affected rendering in development and production.

## Key takeaways and detail locators

- In development, a hierarchy violation raised an error and crashed the application. In production, rendering continued without an error, but the view could be blank or the layout incorrect (L17–21).
- `AccordionItem` required an `Accordion` parent. The guide illustrated the diagnostic for nesting it inside `Box` and showed the corrected hierarchy (L27–69).
- `FullPageView` could appear only at the root of the `stripe.dashboard.fullpage` viewport. The guide illustrated the diagnostic for nesting it inside `FocusView` and showed the corrected root layout (L71–116).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-component-hierarchy-constraints-2026-11-07|stripe-apps/component-hierarchy-constraints · 2026-11-07]]
