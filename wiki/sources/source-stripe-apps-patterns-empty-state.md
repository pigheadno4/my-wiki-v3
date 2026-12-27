---
title: "Stripe — Empty states for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/empty-state"
raw_files:
  - "stripe-stripe-apps-patterns-empty-state-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-patterns-empty-state-2026-11-07|stripe-apps/patterns/empty-state · 2026-11-07]]
