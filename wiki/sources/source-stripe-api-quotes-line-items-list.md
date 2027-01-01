---
title: "Stripe — List Billing Quote line items"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/line_items/list"
raw_files:
  - "stripe-api-quotes-line-items-list-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes, line-items]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. Retrieving a [[stripe-billing-quotes|Billing Quote]] can include a `line_items` property with the first handful of items. `GET /v1/quotes/{id}/line_items` retrieves the full collection through pagination using the required Quote ID. The capture gives no exact count for the embedded preview (lines 5–7, 22–26 and 72–88).

The collection supports `starting_after` and `ending_before`. `limit` ranges from 1 to 100 and defaults to 10. The returned `data` array contains up to `limit` Line Item objects and is empty when no items remain (lines 77–88).

- [[source-stripe-checkout-adjustable-quantities#January 2026 Clover LineItem adjustable quantity readback]] — 2026-01-28.clover reference. Dated adjustable quantity readback on Checkout, Payment Links and Quotes.

## Example scope

The `2026-10-28.endive` example configures a monthly recurring Price in its prerequisite, while its response illustrates a one-time Price with `recurring: null` and `livemode: false`. The response illustrates a line-item envelope and does not establish how the monthly prerequisite was represented (lines 13–25 and 30–70).

## Related Pages

- [[source-stripe-api-quotes]] and [[source-stripe-api-quotes-object]] — Billing Quote API family and fields.
- [[source-stripe-api-quotes-line-items-upfront-list]] — separate computed upfront collection.

## Raw Sources

- [[raw/stripe-api-quotes-line-items-list-2026-11-07|Retrieve a quote's line items, captured 2026-11-07]]
