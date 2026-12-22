---
title: "Stripe — Commerce report"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/commerce"
raw_files:
  - "stripe-reports-report-types-commerce-2026-11-07.md"
tags: [stripe, agentic-commerce-product-feed]
---

## Overview

The November 7, 2026 Commerce report reference documented a CSV snapshot of the catalog imported through Stripe’s product feed. Sellers could use the export for bulk edits and re-import or to reconcile imported data with Stripe’s records.

## Key takeaways and detail locators

- The run parameter table listed `catalog_feed.product.1` with no required parameters specified and `columns` as optional (L11–17).
- The CSV schema marked all 62 listed columns as default output. These markings describe the export and do not establish required product feed inputs (L19–82).
- For reconciliation, the schema identified products by `id` and grouped variants by `item_group_id`. It distinguished inventory tracking status from available quantity and documented base price, sale price and the sale price’s ISO 8601 effective date range (L49–54, L61, L68–69).
- The reference described re-import as a use for the export and linked to the product feed overview. It supplied no re-import procedure or executable report workflow (L9, L84–86).

## Related

- [[stripe]]
- [[stripe-agentic-commerce-product-feed]]

## Raw Sources

- [[raw/stripe-reports-report-types-commerce-2026-11-07|reports/report-types/commerce · 2026-11-07]]
