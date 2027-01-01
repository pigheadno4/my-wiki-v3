---
title: "Stripe — List Customers"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/list"
raw_files:
  - "stripe-api-customers-list-2026-11-07.md"
tags: [stripe, customers, billing, pagination, test-clocks, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] Customers v1 REST reference documents `GET /v1/customers`. It returns Customer objects sorted by creation date, most recent first. The optional `created` filter selects a creation interval and `email` requires an exact, case-sensitive match (raw lines 5–16, 58–66, 80–82).

## Test-clock coverage and pagination

The list omits customers associated with test clocks when `test_clock` is absent. Supply a test clock ID to list customers associated with that specific clock. An unfiltered traversal therefore does not include those test-clock customers (raw lines 77–78).

`limit` accepts 1–100 and defaults to 10. `starting_after` gets the next page and `ending_before` the previous one. The `2026-10-28.endive` request illustrates `limit=3`. The response shows one test-mode Customer and `has_more: false`. The API returns an empty `data` array when no further customers are available (raw lines 11–56, 68–82).

- [[source-stripe-api-test-clocks-create]] — Test Clocks Create API beside Customer visibility controls.

## Related

- [[stripe-subscriptions#Customer Models]] — Customers v1 and Accounts v2 context
- [[source-stripe-billing-apis#11 API objects]] — Customers v1 object in the Billing model
- [[source-stripe-api-customers-object]] — Customer fields and expandable attributes

## Related raw API references

- [[raw/stripe-api-customers-retrieve-2026-11-07|Retrieve a customer]] — single-Customer endpoint

## Raw Sources

- [[raw/stripe-api-customers-list-2026-11-07|2026-11-07 List all customers API reference]]
