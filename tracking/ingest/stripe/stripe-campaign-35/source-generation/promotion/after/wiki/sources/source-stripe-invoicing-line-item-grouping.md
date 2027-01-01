---
title: "Stripe Invoice Summary Items"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/line-item-grouping"
raw_files:
  - "stripe-invoicing-line-item-grouping-2026-11-07.md"
tags: [stripe, invoicing, invoices, line-items]
---

## Early access and draft invoice summary items

The November 2026 [[stripe]] guide presents Invoice Summary Items as early access with an email registration prompt. It gives a draft-invoice workflow for assigning existing lines to groups. [[source-stripe-invoicing-group-line-items#November 2026 invoice line grouping with CEL|Dynamic line grouping]] has its own guide.

On an existing draft invoice, create a summary item through `POST /v1/invoices/{invoice_id}/summary_items`. Its `description` becomes the group's rendered header. To create groups in bulk through Invoice Create or Update, the guide uses `rendering.summary_items_data`. Its Create example adds two empty summaries. Expand `rendering.summary_items` to read the summary items back.

## Membership, reordering and deletion

- On the single-line update endpoint, set `rendering.summary_item` to the summary item ID. Use that same endpoint to change the association or ungroup a line.
- The guide describes Invoice Update to reorder, delete or update summaries. The reorder example supplies existing IDs in the new order in `rendering.summary_items_data`. Clear that field to delete all summary items. The two examples print the Invoice collection URL without an invoice ID. They illustrate fields and ordering while the [Invoice Update reference](https://docs.stripe.com/api/invoices/update.md) supplies the operation route.
- Delete a single summary with `DELETE /v1/invoices/{invoice_id}/summary_items/{summary_item_id}`. Deleting summaries ungroups their associated lines.

## Visibility rules

By default, all assigned lines render. Set the summary item's `display_items=none` to show only the header and hide every assigned line. In the documented workflow, the individual-line exception is a 0 USD line. Set its `rendering.display=hidden_if_zero` through the line update endpoint. The guide says Stripe hides that line wherever the customer views the invoice when the amount is 0 USD. The capture supplies neither an API version nor a non-USD example for that rule.

## Related Pages

- [[stripe-index#api/invoice-line-item|Invoice Line Item API index]]
- [[source-stripe-subscriptions-invoices#Update a single draft invoice line item|Update a single draft invoice line item]]
- [[source-stripe-api-invoice-rendering-template-object#Related|Rendering template object and revision routes]]
- [[source-stripe-invoicing-group-line-items#November 2026 invoice line grouping with CEL|Dynamic invoice grouping with CEL]]

## Raw Sources

- [[raw/stripe-invoicing-line-item-grouping-2026-11-07|November 2026 Invoice Summary Items guide]]
