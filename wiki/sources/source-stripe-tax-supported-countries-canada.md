---
title: "Stripe — Tax in Canada"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/canada"
raw_files:
  - "stripe-tax-supported-countries-canada-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described Stripe Tax calculation, collection, registration monitoring and filing for sales into Canada, including provincial differences and cross-border transactions.

## Key takeaways and detail locators

- Canadian federal and provincial taxes had different registration and collection rules by province. The guide linked to [Collect tax in Canada](https://docs.stripe.com/tax/supported-countries/canada/collect-tax.md) for provincial registration resources and coverage (L9–21).
- Stripe monitored registration thresholds only for sales outside the business’s home country. Email and Dashboard alerts indicated possible registration obligations. After registering with the relevant authority, merchants added their registrations in Dashboard Locations to start collection (L23).
- Product tax codes distinguished digital products, services and physical goods. **All sales** covered domestic and cross-border sales. **Remote sales** covered only sellers whose Stripe origin address was in a different country from their tax registration. Domestic sales generally attracted tax unless exempt, zero-rated or subject to a reduced rate (L29–35).
- Cross-border calculations considered business, customer and activity locations, registrations added to Stripe, product classification and customer status. Digital products were generally taxable in the customer’s country. For cross-border business sales of digital products, reverse charge could apply, with the seller issuing an invoice so the customer could calculate tax (L39–46).
- Stripe applied a zero rate to physical goods exported to customers in another country. It did not calculate possible destination-country taxes or customs duties (L46).
- Stripe’s Canadian filing service covered only simplified GST/HST returns for eligible non-resident businesses registered under that regime. The guide linked to separate Tax Complete and application requirements. It also listed filing partners and reports of completed tax transactions in Dashboard Locations. Merchants remained responsible for return accuracy and tax payment (L50–54).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-canada-2026-11-07|tax/supported-countries/canada · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-canada-collect-tax-2026-11-07|tax/supported-countries/canada/collect-tax · 2026-11-07]] — Tax collection in Canada by jurisdiction, covering Federal, British Columbia, Manitoba, Quebec and Saskatchewan options
  - Federal `?tax-jurisdiction-canada=federal` (uncollected)
  - British Columbia `?tax-jurisdiction-canada=british-columbia` (uncollected)
  - Manitoba `?tax-jurisdiction-canada=manitoba` (uncollected)
  - Quebec `?tax-jurisdiction-canada=quebec` (uncollected)
  - Saskatchewan `?tax-jurisdiction-canada=saskatchewan` (uncollected)
