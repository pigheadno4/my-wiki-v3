---
title: "Stripe — List Billing Quotes"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/list"
raw_files:
  - "stripe-api-quotes-list-2026-11-07.md"
tags: [stripe, api-v1, quotes, billing, pagination]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/quotes` lists [[stripe-billing-quotes|Billing Quotes]] and can filter by `customer`, `customer_account`, or `status` (`accepted`, `canceled`, `draft`, or `open`). `customer_account` identifies the account representing the customer. The reference leaves the behavior of combined recipient filters unspecified (lines 98–121).

## Test-clock visibility and paging

- `test_clock` selects Quotes associated with the specified clock. The reference says Quotes with test clocks are omitted if both `test_clock` and `customer` are unset. It names `customer` in that condition and leaves the `customer_account` case unresolved (lines 100–104 and 123–124).
- `starting_after` and `ending_before` page through the `data` array. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no Quotes remain (lines 106–113 and 126–128).
- The `2026-10-28.endive` example requests three results and shows one non-live open Quote with `has_more: false` (lines 11–16 and 20–96).

- [[source-stripe-api-test-clocks-create]] — Test Clocks Create API alongside the separate Quote visibility qualification.

## Related Pages

- [[source-stripe-api-quotes]] — Billing Quotes API family.
- [[source-stripe-api-quotes-object]] — Quote object fields and states.

## Raw Sources

- [[raw/stripe-api-quotes-list-2026-11-07|List all quotes, captured 2026-11-07]]
