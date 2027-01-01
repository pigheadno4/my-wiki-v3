---
title: "Stripe — Standalone Tax APIs"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/standalone-tax-api"
raw_files:
  - "stripe-tax-standalone-tax-api-2026-12-29.md"
  - "stripe-tax-standalone-tax-api-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Standalone Tax APIs

Use the standalone `Tax Calculations` and `Tax Transactions` APIs with PaymentIntents or off-Stripe payments to calculate tax, record transactions and handle reversals. Without an active tax registration in the customer’s jurisdiction, the calculation returns zero tax.

- For a customer-configured v2 `Account`, pass its ID to the Retrieve a Customer request and use the associated `Customer` ID as `customer` in the calculation. `customer_account` is unsupported. Use IP geolocation only for estimates before collecting a postal address (L52–56, L161–181).
- The calculation uses line-item `amount` and `tax_behavior` instead of associated `Price` values. An explicit line-item `tax_code` takes precedence over the Product’s code, followed by the Tax Settings default (L103, L148, L546).

> [!warning] Contradiction
> The December 29 standalone example still attributes tax to Naperville for a Florida seller shipping to Springfield, Illinois (L226–247). The earlier wiki chapter reported that the ship-from guide defaulted to the Florida head office because Illinois was absent from its exceptions. The standalone example alone cannot resolve that sourcing question.

On November 7, 2026, Stripe discouraged using IP location for final tax, described ignored Product values and documented only Customer mappings under the Account or Customer heading (L52–56, L148, L161–177). On December 29, 2026, Stripe explicitly instructed readers against IP-based final tax, clarified line-item precedence over associated Price values and added the v2 Account lookup procedure. Preliminary IP estimates, Product tax-code fallback and Customer address precedence stayed the same (L52–56, L148, L161–181). December also corrected two November examples. The Illinois breakdown changed `inclusive` from `true` to `false` for 78 in exclusive tax. Colorado’s requested shipping amount changed from 400 to zero, matching the response, and the example fee rose from 28 to 31 USD cents, exclusive tax from 68 to 71 and total from 1068 to 1071 (November L230–255, L306–355, December L234–259, L310–359). These examples do not establish a rate change.

Evidence — [[raw/stripe-tax-standalone-tax-api-2026-12-29|Standalone Tax APIs, December 29]] · L9–15, L52–56, L148, L161–181, L226–259, L276–300, L310–361

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-tax-standalone-tax-api-2026-12-29|December 29, 2026 · Standalone Tax APIs]]

- [[raw/stripe-tax-standalone-tax-api-2026-11-07|tax/standalone-tax-api · 2026-11-07]]
