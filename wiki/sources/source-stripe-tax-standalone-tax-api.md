---
title: "Stripe — Standalone Tax APIs"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/standalone-tax-api"
raw_files:
  - "stripe-tax-standalone-tax-api-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described using the Tax Calculations and Tax Transactions APIs directly with PaymentIntents or off-Stripe payments to calculate tax, record transactions and handle reversals. It documented calculation inputs, reverse charges, delivery fees and error recovery. Tax calculation required an active registration in the relevant jurisdiction. Without one in the customer’s location, the calculation returned zero tax (L7–11).

> [!warning] Contradiction
> The November 7, 2026 standalone Tax API example used Naperville, Illinois as the origin for a Florida business shipping to Springfield, Illinois (L222–243). For a Florida head office, the [[source-stripe-tax-ship-from-address|ship-from guide]] would default to the head office because its US exceptions did not list Illinois (L79–88). The sourcing conflict remains unresolved.

## Key takeaways and detail locators

- Shipping calculations used `shipping_cost` with explicit values or an existing ShippingRate’s amount, tax code and tax behavior. The Handling Charge code `txcd_92010004` was prohibited in `line_items`. Tax was added to line and shipping amounts by default. Either could use `tax_behavior=inclusive` for tax already included in the price (L13–49, L101–144).
- An explicit line-item tax code took precedence over the Product’s code. The calculation ignored other Product values, including price and tax behavior. If neither the request nor the Product supplied a code, the Tax Settings default applied (L146–158, L542–550).
- The existing Customer mapping used the shipping address first and otherwise the Customer address. It also populated available IP address, exemption and tax ID fields. Despite the Account or Customer heading, the guide supplied only Customer mappings. Stripe recommended IP geolocation for preliminary estimates and discouraged using it for final tax because the location could be inaccurate (L52–56, L161–177).
- Customer tax IDs enabled automatic reverse-charge determination. Invalid formatting returned `tax_id_invalid`. Government database verification required separate customer tax ID validation before calculation. When reverse charge applied, the customer accounted for tax and the merchant had to issue an invoice stating “Tax to be paid on reverse charge basis.” instead of collecting tax (L67–99).
- The guide illustrated `taxability_override=customer_exempt` for exempt customers and allowed `reverse_charge` to force that treatment when tax IDs were unavailable or the merchant had independently determined that reverse charge applied (L180–215).
- `ship_from_details` could identify a shipping origin different from the main business location. The Illinois example attributed the calculation to Naperville, where the goods shipped from, rather than Springfield or the seller’s Florida business location (L218–243).
- The guide covered flat retail delivery fees in Colorado and Minnesota after adding a `state_retail_delivery_fee` registration. Qualifying physical deliveries of taxable goods could incur the fee even with free shipping. The calculation called for a physical product tax code, such as Clothing and Footwear `txcd_30011000`. Eligibility varied by item, with separate state guidance linked at L293–296 (L272–296).
- The merchant had to add the fee to the order total and remit it to the state. Failure to collect left the merchant liable. The guide placed the delivery-level fee in `shipping_cost.amount_tax` and a separate `tax_breakdown` entry with `rate_type=flat_amount` (L278, L315–361).

> [!warning] Contradiction
> The Illinois example requested exclusive tax and reported 78 in `tax_amount_exclusive`, yet its breakdown marked the same 78 as inclusive (L230, L248–255). The Colorado example requested shipping of 400 but returned a shipping amount of zero (L306, L319–323). Both discrepancies remain unresolved. Neither example establishes live behavior.

- The top-level `tax_breakdown` supplied a display summary. Expanding `line_items.data.tax_breakdown` exposed local taxes and taxability reasons. The guide recommended localized `display_name` for checkout display and cautioned that `tax_type` could differ from reports and exports, including its lack of distinction between US sales and use tax (L366–389, L395–504).
- For `Invalid tax code`, the guide recommended checking for empty, null, misspelled or nonexistent codes, supplying a valid code, reviewing the default and Product assignments, and tracing the value from the database or front end to the server making the API call (L515–558).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-standalone-tax-api-2026-11-07|tax/standalone-tax-api · 2026-11-07]]
