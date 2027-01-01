---
title: "Stripe — Tax in Latin America and the Caribbean"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/latin-america-and-caribbean"
raw_files:
  - "stripe-tax-supported-countries-latin-america-and-caribbean-2026-12-29.md"
  - "stripe-tax-supported-countries-latin-america-and-caribbean-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Tax in Latin America and the Caribbean

The December 29, 2026 guide describes where sellers can use Stripe Tax to calculate, collect and report tax in Latin America and the Caribbean. It explains when Stripe Tax would calculate Brazil’s new CBS and IBS for non-resident digital service sellers and how to download completed transaction exports.

- Mexico supports domestic and cross-border calculations for any assigned product tax code. Elsewhere in the supported region, collection requires a remote seller without local physical presence, and calculation covers only digital products. Stripe monitors thresholds only outside the seller’s home country. After registering locally, add the registration in Dashboard Locations (L9–11, L17–21, L27).
- Brazil expected sellers without a physical presence there to register for and collect CBS and IBS on digital services sold to Brazilian customers in 2027. Timelines and rules for registration, returns and invoicing remained unpublished. Stripe Tax would calculate these taxes only once the obligation took effect and government systems were fully operational (L13).

November 7, 2026 gave regional eligibility rules without Brazil-specific CBS or IBS guidance and directed readers to Locations for reports (L9–15, L51). December 29 added Brazil’s conditional 2027 outlook and directed readers to Dashboard Tax → Quick actions → Export transactions for itemized or summarized exports (L13, L53–60). Seller and product limits, registration through Locations and the seller’s filing and remittance responsibility stayed the same (November 7 L11, L19, L25, L53 and December 29 L11, L21, L27, L62).

Evidence — [[raw/stripe-tax-supported-countries-latin-america-and-caribbean-2026-12-29|Tax in Latin America and the Caribbean, December 29]] · L9–13 regional eligibility and Brazil, L17–27 registration and product coverage, L31–47 domestic and cross-border treatment, L51–62 filing partners and transaction exports.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-tax-supported-countries-latin-america-and-caribbean-2026-12-29|December 29, 2026 · Tax in Latin America and the Caribbean]]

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
