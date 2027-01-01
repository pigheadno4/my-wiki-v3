---
title: "Stripe — List Billing Quote upfront line items"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/line_items/upfront/list"
raw_files:
  - "stripe-api-quotes-line-items-upfront-list-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes, line-items]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. Retrieving a [[stripe-billing-quotes|Billing Quote]] can include `computed.upfront.line_items`, a preview of the first upfront items. `GET /v1/quotes/{id}/computed_upfront_line_items` returns the full paginated upfront collection for the required Quote ID. The capture leaves the preview size and upfront inclusion rules unspecified (lines 5–7, 22–26 and 72–88).

Use `starting_after` and `ending_before` to page through the returned `data` array. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no upfront items remain (lines 77–88).

## Example scope

The `2026-10-28.endive` example uses a monthly recurring Price in the prerequisite, but the response illustrates a non-live one-time Price with `recurring: null`. The fixture does not establish whether or how the prerequisite item was included in upfront totals (lines 13–25 and 30–70).

## Related Pages

- [[source-stripe-api-quotes]] and [[source-stripe-api-quotes-object]] — Billing Quote API family and object.
- [[source-stripe-api-quotes-line-items-list]] — separate ordinary line-item collection.

## Raw Sources

- [[raw/stripe-api-quotes-line-items-upfront-list-2026-11-07|Retrieve a quote's upfront line items, captured 2026-11-07]]
