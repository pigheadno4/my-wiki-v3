---
title: "Stripe — List Invoice Items"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoiceitems/list"
raw_files:
  - "stripe-api-invoiceitems-list-2026-11-07.md"
tags: [stripe, billing, invoices, invoice-items, api, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/invoiceitems`. It returns Invoice Item objects newest-created first. Use it to find pending or attached Invoice Items. For the complete set of invoice lines, see [[source-stripe-subscriptions-invoices#Retrieve all invoice line items]] for the separate `GET /v1/invoices/{id}/lines` route.

## Filter pending or attached items

- `pending=true` limits results to items without an invoice. `pending=false` limits results to attached items. Omit it to leave attachment status unfiltered.
- Filter by creation interval (`created`), Customer (`customer`), customer-representing Account (`customer_account`), or Invoice (`invoice`). When specifying an invoice, no customer identifier is needed. The capture does not define precedence when both customer selectors are supplied.

See raw lines 64–83 for the exact parameter descriptions. See [[source-stripe-subscriptions-invoices#Adding items to invoices]] and [[stripe-subscriptions-invoices#Adding charges to invoices]] for creation and attachment context.

## Page through results

Use object-ID cursors `starting_after` for the next page and `ending_before` for the previous page. `limit` ranges from 1 to 100 and defaults to 10. The `data` array contains up to that many `invoiceitem` objects and is empty when no more are available. See [[source-stripe-api-pagination]] and raw lines 73–90.

The example request sets `limit=3` and uses API version `2026-10-28.endive`. The non-live response shows one Invoice Item with `invoice=null` and `has_more=false` although the request does not set `pending` (raw lines 9–60).

## Raw Sources

- [[raw/stripe-api-invoiceitems-list-2026-11-07|List Invoice Items, captured 2026-11-07]]
