---
title: "Stripe — Apps UI testing"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/ui-testing"
raw_files:
  - "stripe-stripe-apps-ui-testing-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described unit testing Stripe Apps UI extensions with the Extension SDK’s remote rendering tools. It recommended Jest and covered asynchronous updates, typed component interactions, custom assertions and mock Dashboard context.

## Key takeaways and detail locators

- For security, Stripe serialized the app’s React code, passed it through an extension loader using an iframe and translated it into a DOM tree in the Dashboard. The SDK tests exercised the remote rendering engine without testing the DOM directly (L9–15).
- `render` returned the root `wrapper` and an `update` function whose promise resolved after the JavaScript event stack cleared. The guide showed awaiting `update()` before assertions involving promises, mocked APIs or React effects (L46–59, L66–83).
- `update()` used React’s `act()` internally. Timer mocks could require calling `act()` directly. The guide required cleaning up timer mocks between tests, using `runOnlyPendingTimers()` and `useRealTimers()` in Jest (L106–108).
- Saved `findX` results immediately became stale. Tests needed to query again after a change. `find` returned a typed descendant or `null`. Omitting the optional TypeScript generic from `findWhere` left props unknown, causing type errors when using `.props` or `.trigger`. `is` served as a type guard (L110–114, L143–166, L196–212).
- `trigger` simulated a function prop call and forwarded additional arguments. `triggerKeypath` supported nested objects with weaker TypeScript guarantees (L226–230, L270–286).
- Importing `@stripe/ui-extension-sdk/testing` automatically loaded Jest matchers for descendant components, exact match counts, props and rendered text (L289–295, L323–329, L357–359).
- The Dashboard supplied context props to app views. For unit tests, `getMockContextProps` generated test values and deep-merged partial overrides into the defaults. The invoice example illustrated mocked object context without establishing Dashboard execution (L385–410).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-ui-testing-2026-11-07|stripe-apps/ui-testing · 2026-11-07]]
