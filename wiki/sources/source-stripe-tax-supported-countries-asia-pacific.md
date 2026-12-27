---
title: "Stripe — Tax in Asia Pacific"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/asia-pacific"
raw_files:
  - "stripe-tax-supported-countries-asia-pacific-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described Stripe Tax collection and calculation coverage in Asia Pacific, regional registration and monitoring limits, cross-border tax treatment, and sellers’ filing responsibilities.

## Key takeaways and detail locators

- Stripe described collection for businesses based in Australia, Hong Kong, Japan, New Zealand, Singapore, and the United Arab Emirates. In those six locations, calculation covered domestic and cross-border sales across all assigned product tax codes. In other supported APAC countries, collection required a remote seller with no physical presence there, and calculation was limited to digital products sold by remote sellers. Stripe used the assigned product tax code to distinguish electronically delivered goods and services from physical goods (L23, L37–39).
- Registration rules varied by country. Stripe monitored thresholds only for sales outside the business’s home country. The Dashboard’s Needs attention tab, email notifications, and Dashboard alerts indicated potential obligations. After registering with the country, sellers added the registration in Dashboard Locations to start collecting there (L9–21, L27–31).
- For domestic sales, where the business and customer were in the same country, Stripe assumed most goods and services were taxable unless specifically exempted by the tax authority (L41–43).
- Cross-border sales included customers in another country or goods shipped between countries. Calculation considered business, customer, and activity locations, registrations added to Stripe, product tax code, and whether the customer was an individual or business (L45–56).
- Digital products were generally taxable in the customer’s country. A cross-border sale to a business could qualify for reverse charge, in which case the seller supplied an invoice so the customer could calculate the tax (L58).
- Stripe applied a zero rate to exports of physical goods shipped to a customer in a different country from the seller. It did not calculate taxes or customs duties that might still apply in the destination country (L60).
- Dashboard Locations provided reports of completed tax transactions. Taxually, Marosa, and Hands-off Sales Tax (HOST) offered filing automation through real-time transaction data synchronization. Sellers remained responsible for filing and remittance, and the regional guide stated that Stripe did not file on their behalf (L62–68).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-asia-pacific-2026-11-07|tax/supported-countries/asia-pacific · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-asia-pacific-collect-tax-2026-11-07|tax/supported-countries/asia-pacific/collect-tax · 2026-11-07]] — Collect tax in Asia Pacific by jurisdiction
  - Armenia `?tax-jurisdiction-asia-pacific=armenia` (uncollected)
  - Australia `?tax-jurisdiction-asia-pacific=australia` (uncollected)
  - Azerbaijan `?tax-jurisdiction-asia-pacific=azerbaijan` (uncollected)
  - Bahrain `?tax-jurisdiction-asia-pacific=bahrain` (uncollected)
  - Bangladesh `?tax-jurisdiction-asia-pacific=bangladesh` (uncollected)
  - Cambodia `?tax-jurisdiction-asia-pacific=cambodia` (uncollected)
  - Georgia `?tax-jurisdiction-asia-pacific=georgia` (uncollected)
  - Hong Kong `?tax-jurisdiction-asia-pacific=hong-kong` (uncollected)
  - India `?tax-jurisdiction-asia-pacific=india` (uncollected)
  - Indonesia `?tax-jurisdiction-asia-pacific=indonesia` (uncollected)
  - Japan `?tax-jurisdiction-asia-pacific=japan` (uncollected)
  - Kazakhstan `?tax-jurisdiction-asia-pacific=kazakhstan` (uncollected)
  - Kyrgyzstan `?tax-jurisdiction-asia-pacific=kyrgyzstan` (uncollected)
  - Laos `?tax-jurisdiction-asia-pacific=laos` (uncollected)
  - Malaysia `?tax-jurisdiction-asia-pacific=malaysia` (uncollected)
  - Nepal `?tax-jurisdiction-asia-pacific=nepal` (uncollected)
  - New Zealand `?tax-jurisdiction-asia-pacific=new-zealand` (uncollected)
  - Oman `?tax-jurisdiction-asia-pacific=oman` (uncollected)
  - Philippines `?tax-jurisdiction-asia-pacific=philippines` (uncollected)
  - Saudi Arabia `?tax-jurisdiction-asia-pacific=saudi-arabia` (uncollected)
  - Singapore `?tax-jurisdiction-asia-pacific=singapore` (uncollected)
  - South Korea `?tax-jurisdiction-asia-pacific=south-korea` (uncollected)
  - Sri Lanka `?tax-jurisdiction-asia-pacific=sri-lanka` (uncollected)
  - Taiwan `?tax-jurisdiction-asia-pacific=taiwan` (uncollected)
  - Tajikistan `?tax-jurisdiction-asia-pacific=tajikistan` (uncollected)
  - Thailand `?tax-jurisdiction-asia-pacific=thailand` (uncollected)
  - Turkiye `?tax-jurisdiction-asia-pacific=turkiye` (uncollected)
  - United Arab Emirates `?tax-jurisdiction-asia-pacific=united-arab-emirates` (uncollected)
  - Uzbekistan `?tax-jurisdiction-asia-pacific=uzbekistan` (uncollected)
  - Vietnam `?tax-jurisdiction-asia-pacific=vietnam` (uncollected)
