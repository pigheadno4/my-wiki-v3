---
title: "Stripe — Tax location-based sales"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/location-sales"
raw_files:
  - "stripe-tax-location-sales-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how Stripe Tax used a saved performance address to determine the place of taxation for individual line items. Event ticket sales required a venue for every line item, while eligible in-person goods and services could use a location to override default sourcing.

## Key takeaways and detail locators

- Businesses still had to supply both their own address and the customer’s address for reverse-charge determination. Product information was also required (L9–21).
- Each line item’s product tax code determined whether a performance location was required, optional or disallowed. Physical goods and most services allowed an override of origin or destination sourcing. Electronic services and digital goods did not allow one (L26–34, L88).
- None of the 14 event and admission ticket codes could serve as the default product tax code. For ticket sales without a specific code, the guide directed businesses to use `txcd_20030000` (General - Services) (L36–39).
- The guide listed 40 supported business countries (L41–84). It identified the Tax Calculations API, Checkout Sessions and Payment Intents as ways to provide performance locations (L94–96). Separate implementation guides for tickets and in-person goods and services were linked at L111–112.
- `POST /v1/tax/locations` allowed 1,000 requests across all sandboxes associated with an account and 5,000 live-mode requests per account per 24 hours. Exceeding the applicable limit returned HTTP `429` with code `rate_limit`. The guide recommended creating one location per venue and caching its `id` for reuse (L98–107).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-location-sales-2026-11-07|tax/location-sales · 2026-11-07]]
