---
title: "Stripe — Tax in Latin America and the Caribbean"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/latin-america-and-caribbean"
raw_files:
  - "stripe-tax-supported-countries-latin-america-and-caribbean-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 regional guide described Stripe Tax calculation, collection and reporting in Latin America and the Caribbean. Mexico had broader seller and product coverage than other supported countries in the region, where calculation was limited to digital products sold by remote sellers.

## Key takeaways and detail locators

- Stripe could collect tax for businesses based in Mexico and calculate tax on domestic and cross-border sales in Mexico for any assigned product tax code. In other listed countries, collection required a remote seller with no physical presence in that country. Stripe used the assigned product tax code to identify digital goods and electronically supplied services (L9–11, L25).
- Registration requirements and qualifying transactions varied by country. Stripe monitored thresholds only for sales outside the business’s home country. The Dashboard’s Needs attention tab showed potential obligations, with email and Dashboard registration alerts. After registering with the country, merchants added the registration in Dashboard Locations to start collection there (L9, L15–19).
- For domestic sales, Stripe generally assumed goods and services were taxable unless the tax authority specifically exempted them. Cross-border calculations considered business and customer locations, registrations added to Stripe, product tax code and whether the customer was an individual or a business (L29–41).
- Digital products were generally taxable in the customer’s country. Cross-border sales to businesses could qualify for reverse charge, in which case the seller provided an invoice so the customer could calculate the tax (L43).
- For physical goods shipped to a customer in a different country from the seller, the guide described a zero rate on the export. Stripe did not calculate potential destination-country taxes or customs duties (L45).
- Taxually, Marosa and Hands-off Sales Tax (HOST) could help automate filing by syncing tax transaction data in real time. Dashboard Locations provided completed tax transaction reports. Merchants remained responsible for filing and remittance, and Stripe did not file on their behalf (L49–53).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-latin-america-and-caribbean-2026-11-07|tax/supported-countries/latin-america-and-caribbean · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-latin-america-and-caribbean-collect-tax-2026-11-07|tax/supported-countries/latin-america-and-caribbean/collect-tax · 2026-11-07]] — Tax collection by jurisdiction in Latin America and the Caribbean
  - Aruba `?tax-jurisdiction-latin-america=aruba` (uncollected)
  - Bahamas `?tax-jurisdiction-latin-america=bahamas` (uncollected)
  - Barbados `?tax-jurisdiction-latin-america=barbados` (uncollected)
  - Chile `?tax-jurisdiction-latin-america=chile` (uncollected)
  - Colombia `?tax-jurisdiction-latin-america=colombia` (uncollected)
  - Costa Rica `?tax-jurisdiction-latin-america=costa-rica` (uncollected)
  - Ecuador `?tax-jurisdiction-latin-america=ecuador` (uncollected)
  - Mexico `?tax-jurisdiction-latin-america=mexico` (uncollected)
  - Peru `?tax-jurisdiction-latin-america=peru` (uncollected)
  - Suriname `?tax-jurisdiction-latin-america=suriname` (uncollected)
  - Uruguay `?tax-jurisdiction-latin-america=uruguay` (uncollected)
