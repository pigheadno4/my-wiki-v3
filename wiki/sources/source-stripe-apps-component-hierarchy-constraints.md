---
title: "Stripe — Apps component hierarchy constraints"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/component-hierarchy-constraints"
raw_files:
  - "stripe-stripe-apps-component-hierarchy-constraints-2026-12-29.md"
  - "stripe-stripe-apps-component-hierarchy-constraints-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Component hierarchy constraints

Stripe Apps developers must place constrained UI components under an allowed parent and choose a root component permitted by the viewport. Hierarchy violations crash the app in development and can leave a blank or incorrect layout in production without reporting an error.

- `AccordionItem` requires `Accordion` and `TaskListItem` requires `TaskList`. `PropertyListItem` accepts `PropertyList` or `PropertyListItem`, `PageModule` accepts `DetailPage` or `OverviewPage`, and `OverviewPage` accepts `FullPageView` or `Tab` (L35–41).
- `FullPageView`, `DetailPage` and `ListPage` must be roots. The `stripe.dashboard.fullpage` viewport accepts those three and `FocusView`. The `onboarding` viewport requires `OnboardingView`. Other viewports impose no root restriction of their own (L42, L84–93).
- To open a `FocusView`, render it alongside the page component in a fragment. Nesting `FullPageView` inside `FocusView` violates the root rule (L95–121).

On November 7, 2026, the guide illustrated parent constraints with `AccordionItem` and explicitly limited `FullPageView` to the `stripe.dashboard.fullpage` root (L27–29, L71–75). On December 29, 2026, it lists allowed parents and roots by viewport, says other viewports impose no root constraint and explains how to open `FocusView` alongside a page (L33–42, L84–95). The development crash and possible silent production layout failure remain unchanged (November 7 L17–21, December 29 L19–23).

Evidence — [[raw/stripe-stripe-apps-component-hierarchy-constraints-2026-12-29|Component hierarchy constraints, December 29]] · Parent component validation L29–42 and Root component validation L84–95. Runtime validation L19–23 covers failure modes.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-component-hierarchy-constraints-2026-12-29|December 29, 2026 · Component hierarchy constraints]]

- [[raw/stripe-stripe-apps-component-hierarchy-constraints-2026-11-07|stripe-apps/component-hierarchy-constraints · 2026-11-07]]
