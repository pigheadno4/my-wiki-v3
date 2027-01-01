---
title: "Stripe — Adds error results to Elements updates"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/elements-update-error-handling"
raw_files:
  - "stripe-changelog-endive-2026-12-16-elements-update-error-handling-2026-12-29.md"
---

## December 29, 2026 · Adds error results to Elements updates

The December 16, 2026 Endive release note documents how Stripe.js integrations can detect handled API and session-validation failures from `elements.update()`. In Stripe.js `dahlia` and later, the Promise resolves with an optional `error` property on failure and an empty object on success.

- Inspect the resolved result’s `error` or the `update-end` event’s `error` to display an error or keep payment submission disabled. Earlier Stripe.js versions return `undefined` from `elements.update()`, so use `update-end` there.
- Invalid options can throw synchronously. Unexpected asynchronous failures can reject the Promise.
- Existing Elements remain mounted after failure. Some options might already have changed, so do not assume rollback or that the displayed amount matches the requested amount.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-elements-update-error-handling-2026-12-29|Adds error results to Elements updates, December 29]] · What’s new, lines 9–13, and Impact, line 17.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-elements-update-error-handling-2026-12-29|December 29, 2026 · Adds error results to Elements updates]]

