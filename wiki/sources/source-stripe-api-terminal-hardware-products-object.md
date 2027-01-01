---
title: "November 2026 Terminal Hardware Product Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/hardware_products/object"
raw_files:
  - "stripe-api-terminal-hardware-products-object-2026-12-29.md"
  - "stripe-api-terminal-hardware-products-object-2026-11-07.md"
tags: [stripe, stripe-terminal, hardware, api]
---

## December 29, 2026 · The TerminalHardwareProduct object

Use `terminal.hardware_product.status` to determine whether a product can be used for new orders. The `type` enum identifies the product model or devkit.

`available` permits new orders and `unavailable` rules them out. Product `unavailable_after` is the latest Unix timestamp across its SKUs only if every SKU has a cutoff. Otherwise it is null. The WisePOS E example with a null cutoff does not establish indefinite availability.

On 2026-11-07, `type` was documented as a string (lines 36–37). On 2026-12-29, it was documented as an enum with 19 values (lines 36–92). The status and cutoff rules were unchanged (2026-11-07 lines 27–34 and 39–40, 2026-12-29 lines 27–34 and 94–95).

Evidence — [[raw/stripe-api-terminal-hardware-products-object-2026-12-29|The TerminalHardwareProduct object, December 29]] · 2026-12-29 example at lines 9–17 and Attributes at lines 27–34, 36–92 and 94–95.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Product status and cutoff

The November 7, 2026 [[stripe|Stripe]] reference defines `terminal.hardware_product`. Status `available` means available for new orders. An `unavailable` Product can no longer be used for order creation (raw lines 19–37).

The nullable Product `unavailable_after` is the latest of its SKU Unix timestamps if all its SKUs have an `unavailable_after` value. Otherwise the Product timestamp is null. The example shows a WisePOS E Product marked `available` with a null cutoff. It does not establish indefinite orderability or availability by country (raw lines 9–17 and 39–40).

## Related Pages

- [[stripe-terminal-hardware-orders#Hardware Orders API (Preview)]] — ordering and country-specific discovery.
- [[source-stripe-terminal-order-and-return-readers#November 2026 Terminal Hardware Products API]] — Product categories and SKU variants.
- [[source-stripe-terminal-order-and-return-readers#Hardware Orders API Preview]] — SKU and shipping routes.

## Raw Sources

- [[raw/stripe-api-terminal-hardware-products-object-2026-12-29|December 29, 2026 · The TerminalHardwareProduct object]]

- [[raw/stripe-api-terminal-hardware-products-object-2026-11-07|Terminal Hardware Product object, captured 2026-11-07]]
