---
title: "Stripe — Tax in the European Union"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/european-union"
raw_files:
  - "stripe-tax-supported-countries-european-union-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how Stripe Tax calculated, collected and reported VAT across EU countries. It distinguished registration options for EU and non-EU sellers, explained how customer status and shipment arrangements affected calculations, and outlined marketplace liability and filing responsibilities.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-physical-goods|physical goods guide]] used **less than 150 EUR** for IOSS (L43). The [[source-stripe-tax-registering|registration guide]] (L228) and EU guide (L66, L82, L141) included consignments worth **exactly 150 EUR**. The captures disagree at the boundary.

## Key takeaways and detail locators

- The guide described calculation coverage across all EU countries, with rates and rules varying by country. Businesses registered with tax authorities before adding registrations in Dashboard Locations. Domestic thresholds and exemptions varied by country. For EU businesses, Stripe monitored registration obligations outside the home country (L9–29).
- The small seller option applied to EU businesses with total EU sales below 10,000 EUR in a calendar year selling digital products or physical goods to individuals in other EU countries. It was available only for the head-office country. Selecting it applied origin-country VAT and replaced individual country monitoring with EU-wide threshold tracking (L33–45).
- After exceeding the threshold, sellers had to collect destination-country VAT through individual country registrations or home-country Union One Stop Shop (OSS). In Stripe, they ended the small seller registration, added a new home-country domestic registration with **No** selected for small seller status, then added the other domestic or OSS registrations (L47–56).
- EU sellers could use home-country Union OSS for goods or services sold to individuals. Non-EU sellers could face registration from their first EU sale and might need a representative for domestic registration. They could use Non-Union OSS in an EU country of their choice for services sold to EU individuals without a tax representative. Union OSS covered their physical goods already in one EU country and shipped to individuals in another (L58–60, L68–78, L84–86).
- Import One Stop Shop (IOSS) covered physical goods imported from outside the EU for EU individuals in consignments worth at most 150 EUR. EU sellers registered in their home country. Non-EU sellers could choose an EU country and normally needed a local intermediary. VAT was charged at checkout with no VAT payable at the border. Stripe assumed goods bought together shipped together. Transactions over 150 EUR fell outside IOSS, with Customs charging customers taxes and duties at the border (L64–66, L80–82).
- Calculation inputs included business, activity and customer locations, registrations added to Stripe, product tax code and customer VAT status. Same-country services used local rates. Digital services generally followed customer location, subject to the small seller exception. For intra-EU cross-border digital services, Stripe prioritized one address instead of comparing two non-conflicting pieces of evidence and retained all location evidence used on the Customer object (L90–103).
- Stripe assumed immovable property and work on movable property were in the customer’s country. Admission followed the event or venue location. Remote services followed customer location for businesses and individuals outside the EU, and seller location for individuals in other EU countries. For `txcd_20030000` General - Services, seller location applied to individuals and customer location to businesses (L105–113).
- For eligible services sold to VAT-registered businesses in another EU country, a European VAT number triggered reverse charge. Stripe calculated no tax, the buyer calculated and remitted VAT, and the seller’s invoice specified reverse charge instead of a tax amount. A domestic tax ID led to consumer treatment. A Dashboard or API customer override enforced reverse charge even without a tax ID and regardless of jurisdiction or other conditions (L115–119).
- Stripe did not support domestic reverse charge or country-specific cross-border eligibility conditions. The guide described an assumption that all services sold to customers with a business tax ID qualified, alongside the more specific domestic-ID exception above (L119–125).
- Domestic goods shipped within the seller’s and customer’s country used local rates. For intra-EU cross-border goods delivered by arrangement with the seller, individuals generally paid destination-country VAT unless the EU seller selected the small seller option. Sales to VAT-registered businesses were taxable in the seller’s country at a zero rate with a valid VAT ID. Without one, Stripe applied the rules for individuals (L127–135).
- Stripe generally treated goods shipped into the EU as zero-rated exports unless the seller enabled cross-border tax calculation in registration settings. The guide associated collection with the seller acting as importer and described no EU VAT on the sale when goods were imported in the customer’s name. IOSS registration overrode the setting for qualifying packages up to 150 EUR. Stripe did not calculate separate import taxes or customs duties (L137–143).
- Marketplace liability depended on involvement in sale terms, payments, ordering or delivery. Payment processing, advertising, listing or redirection alone was insufficient. Typical cases included digital services, goods held in the EU and sold by non-EU sellers to EU individuals, and imports for EU individuals in packages worth at most 150 EUR. Other arrangements could also create liability. Deemed resale applied only for VAT purposes and did not change commercial title transfer (L145–157).
- Where a liable marketplace exclusively handled the sales, the guide described a customer-country registration exception for EU sellers of digital services or imported low-value goods. Its separate non-EU seller section covered digital services or goods sold exclusively through marketplaces responsible for collection (L31, L74).
- Dashboard Locations provided completed tax transaction reports. Businesses filed domestic returns in each registration country and a separate return for each OSS scheme in its registration country. Union OSS sellers remitted VAT to their local authority for distribution. Stripe’s automated filing offer covered eligible businesses filing Irish Non-Union OSS VAT returns. Partner filing depended on supported locations (L60, L159–171).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-european-union-2026-11-07|tax/supported-countries/european-union · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-european-union-collect-tax-2026-11-07|tax/supported-countries/european-union/collect-tax · 2026-11-07]] — Stripe Tax country selector for tax calculation, collection, and reporting in the European Union
  - Austria `?tax-jurisdiction-european-union=austria` (uncollected)
  - Belgium `?tax-jurisdiction-european-union=belgium` (uncollected)
  - Bulgaria `?tax-jurisdiction-european-union=bulgaria` (uncollected)
  - Croatia `?tax-jurisdiction-european-union=croatia` (uncollected)
  - Cyprus `?tax-jurisdiction-european-union=cyprus` (uncollected)
  - Czechia `?tax-jurisdiction-european-union=czechia` (uncollected)
  - Denmark `?tax-jurisdiction-european-union=denmark` (uncollected)
  - Estonia `?tax-jurisdiction-european-union=estonia` (uncollected)
  - Finland `?tax-jurisdiction-european-union=finland` (uncollected)
  - France `?tax-jurisdiction-european-union=france` (uncollected)
  - Germany `?tax-jurisdiction-european-union=germany` (uncollected)
  - Greece `?tax-jurisdiction-european-union=greece` (uncollected)
  - Hungary `?tax-jurisdiction-european-union=hungary` (uncollected)
  - Ireland `?tax-jurisdiction-european-union=ireland` (uncollected)
  - Italy `?tax-jurisdiction-european-union=italy` (uncollected)
  - Latvia `?tax-jurisdiction-european-union=latvia` (uncollected)
  - Lithuania `?tax-jurisdiction-european-union=lithuania` (uncollected)
  - Luxembourg `?tax-jurisdiction-european-union=luxembourg` (uncollected)
  - Malta `?tax-jurisdiction-european-union=malta` (uncollected)
  - Netherlands `?tax-jurisdiction-european-union=netherlands` (uncollected)
  - Poland `?tax-jurisdiction-european-union=poland` (uncollected)
  - Portugal `?tax-jurisdiction-european-union=portugal` (uncollected)
  - Romania `?tax-jurisdiction-european-union=romania` (uncollected)
  - Slovakia `?tax-jurisdiction-european-union=slovakia` (uncollected)
  - Slovenia `?tax-jurisdiction-european-union=slovenia` (uncollected)
  - Spain `?tax-jurisdiction-european-union=spain` (uncollected)
  - Sweden `?tax-jurisdiction-european-union=sweden` (uncollected)
