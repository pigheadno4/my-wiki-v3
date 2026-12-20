---
title: "Stripe — List all plans"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/plans/list"
raw_files:
  - "stripe-api-plans-list-2026-11-07.md"
tags: [stripe, api-v1, billing, plans, pagination]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/plans` lists Plans. See [[source-stripe-billing-apis|Billing APIs]], [[source-stripe-api-plans-create|Create a plan]], and [[source-stripe-api-plans-update|Update a plan]] for related routes.

## Filters and pagination

- Filter by `active` (use `false` for inactive Plans), by `product`, or by `created`. The creation-time filter takes an integer Unix timestamp supplied as a string or a dictionary of query options (lines 52–56 and 64–65).
- Use `starting_after` to fetch the next page or `ending_before` for the previous page. `limit` ranges from 1 to 100 and defaults to 10. The response dictionary has a `data` array of up to `limit` Plan objects. The array is empty when no more Plans are available (lines 58–72).
- The `2026-10-28.endive` illustration requests `limit=3` and returns one monthly Plan with `has_more: false` (lines 11–47).

- [[raw/stripe-changelog-2020-08-27-deprecates-auto-expansion-plan-tiers-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical Plan tiers expansion.

## Raw Sources

- [[raw/stripe-api-plans-list-2026-11-07|List all plans, captured 2026-11-07]]
