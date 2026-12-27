---
title: "Stripe — Tax in Africa"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/africa"
raw_files:
  - "stripe-tax-supported-countries-africa-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 Stripe Tax guide described tax calculation, collection and reporting for sales into supported African countries. Collection required a remote seller with no physical presence in Africa. Registration requirements and eligible transactions varied by country.

## Key takeaways and detail locators

- Stripe monitored registration thresholds only for sales outside the seller’s home country. The Dashboard’s Needs attention tab showed potential obligations, with email and Dashboard alerts for registration. The guide directed sellers to verify requirements with each government, register with the country and then add the registration in Dashboard Locations to start collection there (L15–21).
- South Africa supported calculation for any assigned product tax code. Other supported African countries limited calculation to digital products sold by remote sellers. The regional exclusions still applied to domestic transactions and exports of physical goods, including shipments to a customer in a different country from the seller (L25–31, L51–53).
- Cross-border calculation considered the seller’s and customer’s locations, registrations added to Stripe, the assigned product tax code and whether the customer was an individual or a business. The code distinguished digital products from physical goods (L35–47).
- Digital products were generally taxable in the customer’s country. Cross-border sales of digital products to businesses could qualify for reverse charge, in which case the seller provided an invoice so the customer could calculate the tax (L49).
- Dashboard Locations provided reports of completed tax transactions. The guide assigned filing and remittance to the seller and stated that Stripe did not file on the seller’s behalf (L55–59).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-africa-2026-11-07|tax/supported-countries/africa · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-africa-collect-tax-2026-11-07|tax/supported-countries/africa/collect-tax · 2026-11-07]] — Stripe Tax in Africa by country for tax calculation, collection, and reporting
  - Angola `?tax-jurisdiction-africa=angola` (uncollected)
  - Benin `?tax-jurisdiction-africa=benin` (uncollected)
  - Botswana `?tax-jurisdiction-africa=botswana` (uncollected)
  - Burkina Faso `?tax-jurisdiction-africa=burkina-faso` (uncollected)
  - Cameroon `?tax-jurisdiction-africa=cameroon` (uncollected)
  - Cape Verde `?tax-jurisdiction-africa=cape-verde` (uncollected)
  - Democratic Republic Congo `?tax-jurisdiction-africa=democratic-republic-congo` (uncollected)
  - Egypt `?tax-jurisdiction-africa=egypt` (uncollected)
  - Ethiopia `?tax-jurisdiction-africa=ethiopia` (uncollected)
  - Ghana `?tax-jurisdiction-africa=ghana` (uncollected)
  - Guinea `?tax-jurisdiction-africa=guinea` (uncollected)
  - Ivory Coast `?tax-jurisdiction-africa=ivory-coast` (uncollected)
  - Kenya `?tax-jurisdiction-africa=kenya` (uncollected)
  - Mauritania `?tax-jurisdiction-africa=mauritania` (uncollected)
  - Mauritius `?tax-jurisdiction-africa=mauritius` (uncollected)
  - Morocco `?tax-jurisdiction-africa=morocco` (uncollected)
  - Nigeria `?tax-jurisdiction-africa=nigeria` (uncollected)
  - Senegal `?tax-jurisdiction-africa=senegal` (uncollected)
  - South Africa `?tax-jurisdiction-africa=south-africa` (uncollected)
  - Tanzania `?tax-jurisdiction-africa=tanzania` (uncollected)
  - Uganda `?tax-jurisdiction-africa=uganda` (uncollected)
  - Zambia `?tax-jurisdiction-africa=zambia` (uncollected)
  - Zimbabwe `?tax-jurisdiction-africa=zimbabwe` (uncollected)
