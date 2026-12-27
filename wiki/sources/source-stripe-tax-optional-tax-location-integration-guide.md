---
title: "Stripe — Tax in-person sales at a specific location"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/optional-tax-location/integration-guide"
raw_files:
  - "stripe-tax-optional-tax-location-integration-guide-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 integration guide explained how to override a product tax code’s default sourcing rule for eligible in-person sales using a line-item `performance_location`. It covered point-of-sale decisions, mixed carts, registration, address validation and Connect account boundaries. Both business and customer addresses remained necessary for reverse-charge determination.

## Key takeaways and detail locators

- For goods received in store or services performed there, the guide allowed a store or reader address only when it represented the actual place of receipt or performance and the tax code marked the location `optional`. Shipped goods used the ship-to address, with a ship-from address when relevant. A card-present payment alone did not establish the tax location. (L9–23)
- Tickets and event admission required a performance location. Digital goods and electronic services used the customer’s location and prohibited the override. Supplying a location for a `not_allowed` code or omitting one for a `required` code could produce an error. (L27–42, L154–162)
- The guide listed the Tax Calculations API, Checkout Sessions, Payment Intents, Payment Links and invoices as ways to supply line-item location IDs. Products could also carry a location through the Dashboard or the API’s `tax_details.tax_code` and `tax_details.performance_location` fields. (L25, L141–152)
- Setup required Stripe Tax and applicable registrations for the sale location. Sandbox calculations incurred no fees. Live-mode calculations incurred a fee after registration. (L44–71)
- Create a Tax Location of type `performance` using an address in a supported country with **All Sales** coverage. The API distinguished invalid addresses from unsupported countries or excluded territories. The guide recommended caching and reusing the returned ID because location creation was rate-limited. (L73–139)
- The `2025-05-28.basil` calculation examples illustrated pet training taxed at the store despite an Irish customer address, and a separate mixed cart where the digital service followed the customer’s location. Each item without an override retained its tax code’s ordinary origin or destination rule. (L164–211)
- For software platforms, the guide assigned tax liability to connected accounts. Each configured its own settings and registrations. API requests used the connected account’s `Stripe-Account` header, with separate registrations, locations and products for each account. Registrations and location IDs could not be shared across accounts. (L213–226)
- For marketplaces, the marketplace assumed liability, configured tax settings and registrations, created locations and products on its own account, and withheld collected tax from connected-account payouts. Connected accounts did not need their own tax settings or registrations in this model. (L213–226)
- The guide proposed tests for US cross-state services, EU cross-border event reverse charges using the customer’s address, and mixed-cart sourcing. It reported no test outcomes. (L228–234)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-optional-tax-location-integration-guide-2026-11-07|tax/optional-tax-location/integration-guide · 2026-11-07]]
