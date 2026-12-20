---
title: "Stripe — ACS Catalog Feed Specification"
type: source
date_ingested: 2026-05-12
date_updated: 2026-11-29
original_format: webpage
raw_files:
  - "stripe-agentic-commerce-concepts-catalog-feed-2026-11-07.md"
  - "stripe-agentic-commerce-product-feed-2026.md"
tags: [stripe, agentic-commerce, product-feed, catalog, inventory, pricing, promotions, csv]
---

## Summary

[[stripe|Stripe]] describes four seller feeds for agent discovery and checkout in [[stripe-agentic-commerce-product-feed|the ACS catalog feed]]. The May 12, 2026 capture is from `/agentic-commerce/product-feed`. The November 7, 2026 capture is from [Stripe’s catalog feed specification](https://docs.stripe.com/agentic-commerce/concepts/catalog-feed). Both describe CSV uploads through the v2 Product Catalog Import API, starting with a full product feed in sandbox to validate it before production. Each product row represents a product or variant.

## Feed processing

- Product accepts `upsert` (default) or `replace`. Upsert updates the supplied rows and leaves absent products alone. Replace treats the file as authoritative and **permanently deletes products absent from it**. Set `delete=true` to remove a specific product or variant. Stripe reads only that row’s `id` and `delete` for removal.
- Inventory and price are incremental updates to IDs already in the product feed. Omitted SKUs retain their prior inventory or price. Promotions are also incremental, and references target existing product IDs or item group IDs. Omitted promotions retain their prior information. A promotion row with `delete=true` permanently removes the matching `promotion_id`.
- `disable_checkout=true` keeps products available for discovery and directs the purchase to the product `link`. An omitted or false flag leaves checkout enabled if the business has completed checkout configuration.

See November raw lines 11–50, 275–315, 332–338 and 394–400, and May raw lines 10–49, 240–278 and 295–301.

- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents#Connected-account catalog import and export]] — Connect SaaS connected-account catalog import and export.

## November product fields and pricing differences

The November field tables specify identifiers, title, description, verified-domain link and main image. Brand is required with stated category exceptions. MPN is required if GTIN is missing. Product category is required if the Google product category is missing. Price and availability are required. Preorders require the availability date. Leave quantity blank for untracked product inventory. The separate inventory feed requires quantity (November raw lines 56–112, 136–157 and 298–307).

The May product and price tables require `sale_price_effective_date` with `sale_price`. November makes the window optional and says no window activates the sale price immediately until it changes or is removed. If supplied, the window needs both dates. May describes fees per unit. November adds optional `fee_basis` for per-order or per-item fees, defaulting to per-item. November also specifies shipping exclusions, shipping tax behavior and product enrichment content (May raw lines 159–170 and 288–293, November raw lines 151–206, 223–241 and 321–330).

- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents#Connected-account catalog import and export]] — Connect SaaS guide gives different sale-price window wording, with applicability unresolved.

## Promotion field reference

The May and November promotion tables list `percent_off`, `amount_off` and `free_shipping`. An ordinary create or update row needs a promotion ID, title, active period with two full timestamps, benefit type, target selection and application type. With `all_products`, leave the inclusion and exclusion lists empty. With `specific_products`, supply at least one SKU or item-group inclusion or exclusion list. Exclusions take precedence over matching inclusions. A `delete=true` row removes the matching `promotion_id` and ignores the other columns. The applicable amount or percentage is required for its benefit type. Free shipping requires a valid redemption code. Review the exact targeting and redemption rules in November raw lines 332–400 and May raw lines 295–366.

## Detail locators

- November raw lines 114–150 cover variants and inventory. Lines 151–206 cover price, tax, fees and shipping. Lines 208–273 cover review signals, product relationships, warnings and labels. Use aggregate review performance data and omit user-level or personally identifying information.
- [[source-stripe-agentic-commerce-for-sellers]] covers seller integration. [[source-stripe-agentic-commerce-sftp-catalog]] separately covers agent-side delivery. See [[stripe-agentic-commerce]] for the suite.

## Raw Sources

- [[raw/stripe-agentic-commerce-concepts-catalog-feed-2026-11-07|Stripe catalog feed specification, captured November 7, 2026]]
- [[raw/stripe-agentic-commerce-product-feed-2026|Stripe product feed specification, captured May 12, 2026]]
