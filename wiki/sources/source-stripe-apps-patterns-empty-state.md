---
title: "Stripe — Empty states for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/empty-state"
raw_files:
  - "stripe-stripe-apps-patterns-empty-state-2026-12-29.md"
  - "stripe-stripe-apps-patterns-empty-state-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Empty state for Stripe Apps

Use `ListPage` with `states.empty` for a full-page list and `DataTable` with `emptyMessage` for a table within a larger layout. Explain why the view is empty and offer an action that fits the cause.

- The guide calls for a new or existing Stripe app and `@stripe/ui-extension-sdk` version `9.2.0` or later as general prerequisites. Use onboarding if the entire app requires setup first (L11–24). The `ListPage` example uses the stable `@stripe/ui-extension-sdk/ui` import (L36–40). Stripe’s December 29, 2026 guide *Upgrade Stripe's UI extension SDK* dates that move from `@stripe/ui-extension-sdk/ui/experimental` and the addition of `search`, `filters`, `sort` and `rowConfig` to `9.5.0` (L34, L46–49).
- Both components show empty states only when there are no items and loading has finished. Offer creation for a first record. When search or filters hide records, offer to clear them. For a filtered table, pair a plain string with a **Clear filters** link in the filter bar. (L36–59, L61–117)
- For one empty section, use a compact `Box` explaining when data appears. Show a spinner during loading and offer retry after a fetch failure. Reserve the empty state for a successful request with zero results. (L119–155)

On November 7, 2026, the guide covered `DataTable` without a separate full-page list pattern (L36–94). On December 29, 2026, it added `ListPage` guidance for `states.empty` and clearing search or filters, and scoped the table guidance to larger layouts (L36–63). The general SDK prerequisite, table message choices, section layout and rendering order stayed the same (November 7, L11–17, L66–146 and December 29, L11–17, L91–171). The December 29, 2026 guide *Upgrade Stripe's UI extension SDK* places the stable `ListPage` import and new search and filter props in `9.5.0` (L34, L46–49).

Evidence — [[raw/stripe-stripe-apps-patterns-empty-state-2026-12-29|Empty state for Stripe Apps, December 29]] · L11–24 for general prerequisites, L36–59 for `ListPage` messages and actions, L61–117 for `DataTable` and filtered results, L119–155 for section layout and rendering order. See *Upgrade Stripe's UI extension SDK*, December 29, 2026, L34 and L46–49 for `ListPage` version details.

Related December 29 guidance — [[source-stripe-apps-upgrade-stripes-ui-extension-sdk#December 29, 2026 · Upgrade Stripe's UI extension SDK|Upgrade Stripe's UI extension SDK]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide described how to explain missing data in Dashboard tables and individual page sections, choose actions based on why a view is empty, and distinguish zero results from loading and fetch failures.

## Key takeaways and detail locators

- The guide called for an existing or new app and `@stripe/ui-extension-sdk` version `9.2.0` or later. It recommended onboarding when the entire app required setup first. (L11–24)
- For tables, the guide recommended the built-in `DataTable` `emptyMessage` prop. It rendered only when `items` was an empty array and the table was no longer loading. The `loading` prop handled the loading phase separately. (L36–38, L92)
- When no records existed yet, the guide recommended an object with `message` and `action` to prompt creation of the first record. When filters returned zero matches, it recommended a plain string and a **Clear filters** link in the filter bar. It warned against prompting users to create a first item when filters hid existing records. (L40–90)
- For one empty section on a multi-section page, the guide showed a compact `Box` with a dashed border, a short unbolded title and a centered secondary caption explaining when data would appear. (L94–118)
- The guide gave loading first priority, followed by a fetch error, a successful empty result and then content. It recommended a spinner while loading and an explanation with a retry option after a failed request. (L120–146)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-empty-state-2026-12-29|December 29, 2026 · Empty state for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-empty-state-2026-11-07|stripe-apps/patterns/empty-state · 2026-11-07]]
