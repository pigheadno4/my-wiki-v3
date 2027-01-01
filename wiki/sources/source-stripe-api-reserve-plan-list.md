---
title: "Stripe — List ReservePlans"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-reserves]
canonical_url: "https://docs.stripe.com/api/reserve/plan/list"
raw_files:
  - "stripe-api-reserve-plan-list-2026-12-29.md"
  - "stripe-api-reserve-plan-list-2026-11-07.md"
---

## December 29, 2026 · List ReservePlans

A `status=active` result does not confirm that a ReservePlan is currently collecting funds. Collection can pause at or above `collection_threshold` while the plan remains active.

List ReservePlans on your own account or one connected account, newest first. The connected-account request example uses `Stripe-Account` and API version `2026-12-16.endive`.

- Filter by `destination` using `risk_reserved` or `settlement_reserved`, or by `status` using `active`, `disabled` or `expired`. Omitting either filter includes all values for that dimension.
- Use `ending_before` for the previous page and `starting_after` for the next. `limit` accepts 1–100 plans and defaults to 10. An empty `data` array indicates no more plans are available.

November 7, 2026 described an `active` plan as reserving funds. December 29, 2026 says it can reserve funds from eligible charges and stays active during a collection pause at or above `collection_threshold` (both captures, line 88). November described previously created plans. December explicitly names your account or one connected account and retains newest-first ordering (both captures, line 7). Both examples use `Stripe-Account`. The December curl example adds a trailing colon to the secret-key argument and changes `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–15). These edits do not establish newly granted access, a required version or when threshold pauses began. Filter values, defaults and pagination remain unchanged (both captures, lines 66–87 and 90–98).

Evidence — [[raw/stripe-api-reserve-plan-list-2026-12-29|List ReservePlans, December 29]] · December 29, 2026, lines 7–15 for account scope and request example, 66–85 for destination, pagination and status filtering, 87–94 for status meanings and 96–98 for results.

## Related

[[stripe]] · [[stripe-reserves]]

## Raw Sources

- [[raw/stripe-api-reserve-plan-list-2026-12-29|December 29, 2026 · List ReservePlans]]

- [[raw/stripe-api-reserve-plan-list-2026-11-07|Previous November 7 capture for comparison]]

