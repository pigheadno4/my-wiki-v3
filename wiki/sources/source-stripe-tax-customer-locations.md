---
title: "Stripe — Collect customer addresses for tax calculation"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/customer-locations"
raw_files:
  - "stripe-tax-customer-locations-2026-12-29.md"
  - "stripe-tax-customer-locations-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Collect customer addresses

Stripe Tax requires a customer location for automatic calculation even without an active registration. Without a registration in that location, the calculation returns zero tax. (L9)

- Checkout and Payment Links use the session address. For Invoicing, Subscriptions and custom integrations, Stripe checks shipping, then Accounts v2 identity or Customer v1 billing, then default payment method billing details in invoice, subscription and account or customer order, then IP. An invalid shipping, identity or Customer billing address stops the search with `customer_tax_location_invalid`. The Tax API guide requires a complete request address without fallback. (L22–44, L105–121, L185–192)
- Without a recognized location, automatic subscription invoices finalize without tax and collection proceeds as usual. Stripe disables automatic tax on the invoice, subscription and any schedule’s current phase and `default_settings`. Standalone automatic finalization and API or Dashboard finalization leave the invoice in draft. Correct and validate the address immediately or, if unobtainable, disable automatic tax on the invoice and any affected subscription before manually finalizing. (L327–366)

November 7, 2026 documented Customer v1 location lookup, validation and draft recovery (L17–41, L306–309, L337–350). December 29, 2026 retained those instructions and added the customer-configured Accounts v2 source field, address order, update validation and recovery steps (L17–44, L105–121, L312–320, L348–366). Canadian and Indian examples changed from `province` to `state`, with `DL` replacing the Delhi name. Both dates supported country plus postal code or province and rejected country alone (November L150–202, December L207–223).

Evidence — [[raw/stripe-tax-customer-locations-2026-12-29|Collect customer addresses, December 29]] · Which customer address we use (L11–44, L105–121, L183–192), Minimal address collection (L194–234), Best practices for collecting customer addresses (L298–323), Handle invoice finalization errors (L325–370)

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide documented how Stripe Tax selected customer locations across Checkout, Payment Links, Customer v1 billing and custom payment integrations, and the Tax API. It covered regional address requirements, calculation accuracy, and invoice finalization and recovery when a location was missing or invalid.

## Key takeaways and detail locators

- Automatic calculation required a customer location even without an active registration. Without a registration in that location, the calculation returned zero tax. Product type did not change the address hierarchy, although a performance location could override default sourcing for eligible in-person goods and services on individual lines. (L9–17)
- Checkout collected addresses for Checkout and Payment Links and used the address collected during the session. Outside those flows, the integration was responsible for address collection. (L19–21, L298–304)
- For Customer v1 Invoicing, Subscriptions and custom payment integrations, Stripe checked shipping, then billing, then billing details from the most specific default payment method in invoice, subscription and customer order, then customer IP. Stripe could supplement incomplete payment method billing details using information such as the card issuer’s country. (L23–41, L103)

> [!warning] Contradiction
> The Stripe Tax concept’s general shipping-to-billing fallback omits a stopping condition. For Customer v1, a present but invalid shipping or billing address raised `customer_tax_location_invalid` instead of advancing to the next source. The guide also described separate rules for Checkout, Payment Links and the Tax API. (L19–41, L105–112)

- The Tax API section required a valid, complete request address, including country and applicable postal code and state. It described direct use of that address without fallback and an error for insufficient input. It did not explain how this rule interacted with the Tax Calculation Create reference’s Customer ID option. (L105–112)
- For Customer v1, Stripe recommended collecting both country and postal code and setting `tax.validate_location` to `immediately` on creation or update. Country codes had to use ISO 3166-1 alpha-2. The guide recommended the Address Resolution API to assess precision before saving. (L116, L292–312)
- **United States.** Country plus ZIP was supported, while country alone or country plus state was insufficient. Stripe recommended a full address for building-level accuracy and advised against relying on IP. ZIP-only calculations used the geographical center of the first five digits, ignoring the ZIP+4 suffix. Unmatched full addresses also fell back to the five-digit ZIP center. Rates could differ from those at the actual address. The guide listed states where ZIP alone was discouraged and described zero tax for overseas US military and diplomatic mail. (L118–148, L232–278)
- **Canada and India.** Both supported country plus postal code or province and rejected country alone. Canada used the province, deriving it from the postal code when necessary. India used the postal code or province name. (L150–202)
- **Other countries.** The table supported country alone. In Europe, collecting state or postal code helped identify excluded territories. Country alone could apply the national rate to customers in those territories. (L204–228, L280–290)
- **Automatic subscription invoice finalization.** With no recognized customer location, the invoice finalized without tax amounts and payment collection followed the invoice’s usual collection method. Stripe disabled automatic tax on the invoice and subscription, recording `finalization_requires_location_inputs` and `requires_location_inputs` respectively. For a schedule, Stripe also disabled it on the current phase and in `default_settings`, both with `requires_location_inputs`. The guide identified the update webhooks and described Dashboard reactivation after obtaining a valid location. (L314–329)
- **Standalone and manual finalization.** Automatic finalization of a standalone invoice left it in draft and emitted `invoice.finalization_failed` with `last_finalization_error[code]` set to `customer_tax_location_invalid`. API or Dashboard finalization also left the invoice in draft and returned an error. The API returned HTTP 400 with that code. (L331–335)
- **Draft invoice recovery.** If an address was available or could be collected, the guide instructed the integration to update the Customer, validate immediately for Customer v1 and finalize manually. If an address could not be obtained, it instructed the integration to set `automatic_tax[enabled]=false` on the invoice and any affected subscription before manually finalizing. (L337–350)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-customer-locations-2026-12-29|December 29, 2026 · Collect customer addresses]]

- [[raw/stripe-tax-customer-locations-2026-11-07|tax/customer-locations · 2026-11-07]]
