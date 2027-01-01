---
title: "Stripe — Loading patterns for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/loading"
raw_files:
  - "stripe-stripe-apps-patterns-loading-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how to show loading feedback for views, sections, tabs and user actions while keeping available content and navigation accessible.

## Key takeaways and detail locators

- The guide required a new or existing app, `@stripe/ui-extension-sdk` version `9.x` or later and a review of the Spinner reference (L11–17).
- It recommended a centered `large` Spinner filling the available space when an entire view depended on one fetch. It also recommended `large` for full-tab loading, `medium` for sections with other content visible and `small` for table cells or compact elements. Sections could load independently so available content appeared immediately (L27–43, L91–97).
- The guide advised starting feedback when a fetch began and using `delay` to avoid a flash if data arrived quickly. Recommended delays were 200–300 ms for most fetches, 0 ms for known-slow operations and 100 ms for view transitions (L19–23, L45–53).
- In tabbed layouts, the guide placed loading states inside individual tabs so the tab bar remained visible and interactive (L55–59).
- For saves and submissions, Button’s `pending` prop displayed progress and disabled the button to help prevent duplicate submissions. The example cleared `isSaving` in `finally` whether `onSave()` succeeded or threw. It showed no error recovery (L61–89).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-loading-2026-11-07|stripe-apps/patterns/loading · 2026-11-07]]
