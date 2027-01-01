---
title: "November 2026 Terminal Hardware Product Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/hardware_products/object"
raw_files:
  - "stripe-api-terminal-hardware-products-object-2026-11-07.md"
tags: [stripe, stripe-terminal, hardware, api]
---

## Product status and cutoff

The November 7, 2026 [[stripe|Stripe]] reference defines `terminal.hardware_product`. Status `available` means available for new orders. An `unavailable` Product can no longer be used for order creation (raw lines 19–37).

The nullable Product `unavailable_after` is the latest of its SKU Unix timestamps if all its SKUs have an `unavailable_after` value. Otherwise the Product timestamp is null. The example shows a WisePOS E Product marked `available` with a null cutoff. It does not establish indefinite orderability or availability by country (raw lines 9–17 and 39–40).

## Related Pages

- [[stripe-terminal-hardware-orders#Hardware Orders API (Preview)]] — ordering and country-specific discovery.
- [[source-stripe-terminal-order-and-return-readers#November 2026 Terminal Hardware Products API]] — Product categories and SKU variants.
- [[source-stripe-terminal-order-and-return-readers#Hardware Orders API Preview]] — SKU and shipping routes.

## Raw Sources

- [[raw/stripe-api-terminal-hardware-products-object-2026-11-07|Terminal Hardware Product object, captured 2026-11-07]]
