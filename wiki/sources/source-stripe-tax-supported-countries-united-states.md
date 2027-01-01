---
title: "Stripe — Collect tax in the United States"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/united-states"
raw_files:
  - "stripe-tax-supported-countries-united-states-2026-12-29.md"
  - "stripe-tax-supported-countries-united-states-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Collect tax in the United States

Businesses selling to US customers can use Stripe Tax to calculate and collect sales tax after registering with the applicable authorities and adding their registrations in Dashboard Locations. The December guide distinguishes transaction exports from location reports and specifies where those reports are available.

- Physical or economic activity can establish nexus. Stripe monitors economic thresholds only outside the business’s home region. Marketplace facilitators generally collect and remit for third-party sellers under each region’s laws.
- For completed transactions, select **Tax** > **Quick actions** > **Export transactions**. For a location report, select **Locations** > **Collecting and filing** > **View report** in the **Tax report** column. Location reports cover DC and all states except Alaska, Delaware, Montana, New Hampshire and Oregon, and exclude Puerto Rico.

On November 7, 2026, Pennsylvania appeared among same-state business-location exceptions. On December 29, 2026, it was absent from that list, while the general customer-location rule remained unchanged (both L119–127). The 2026 Alabama Severe Weather Preparedness dates changed from February 21–23 to February 20–22, and December added Sitka, Alaska’s November 27–28 Sales Tax Free Days (November L141–177, December L141–178). November directed readers to Locations for completed transaction reports (L218). December separated transaction exports from location reports and specified regional exclusions for location reports (L219–228).

Evidence — [[raw/stripe-tax-supported-countries-united-states-2026-12-29|Collect tax in the United States, December 29]] · L75–98 for nexus and registration, L115–135 for sourcing, L139–178 for 2026 holidays, L215–232 for reporting and marketplace liability.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Stripe Tax handled US sales tax monitoring, registration, calculation, collection and reporting for businesses selling to US customers, including sellers based abroad. It distinguished regional sourcing rules, performance locations and marketplace facilitator obligations.

## Key takeaways and detail locators

- Physical activity, such as employing remote workers or storing inventory, and economic activity, such as transaction volume or value, could establish nexus. Stripe monitored economic thresholds only for sales outside the business’s home region. The Dashboard’s Needs attention tab and alerts helped identify potential obligations (L75–86).
- The guide described calculation coverage across US states, the capital and territories. L22–73 preserve the exact `collect-tax.md?tax-jurisdiction-united-states=` links for all 50 states, the District of Columbia and Puerto Rico. These selectors provide navigation only and do not establish individual registration requirements or collection status (L18–73).
- The guide called for separate registration with each applicable authority. It described self-registration and Tax Complete’s Register for me option, specifically identifying remote sellers as able to use Stripe to register. After state registration, businesses added the registration in Dashboard Locations to begin collection. The SSUTA registration site covered 24 member states, which retained their own product and service taxability rules (L13–16, L88–98).
- Calculation inputs included business and customer locations, Stripe Tax registrations, the assigned product tax code, customer status and performance location. Stripe described verifying and geocoding addresses to match jurisdiction boundaries (L100–113).
- For a US head office and a customer in different states or territories, including cases where only one was in DC, the guide specified customer-location sourcing. The same location rule generally applied within a state or territory and applied when both parties were in DC (L115–123).
- For same-state sales, Arizona, Illinois, Missouri, Pennsylvania, Tennessee and Virginia used the business location. California used the head office for state, county and city taxes and the customer location for district taxes. Mississippi, Ohio, Texas and Utah used the head office for physical and digital goods and the destination for services (L123–127).
- For a head office outside the US, sales of goods and services to US customers generally used the customer location. Without a registration in the customer’s US state, Stripe treated a cross-border sale of goods as a zero-rated export in the head office country (L129–131).
- For event or amusement admission, a relevant product tax code and a performance location address made the performance location decisive regardless of the head office or customer location (L133–135).
- Stripe used the assigned product tax code to determine US sales tax holiday applicability. The separate tables give regions, holiday names, linked references and date ranges for 2026 (L141–177) and 2025 (L179–212), with the applicability rule at L137–139.
- Filing and remittance were separate steps. The guide described automated US filing with Stripe, filing partners or self-filing using Stripe Tax reports. It named Taxually, Marosa and Hands-off Sales Tax (HOST) as partners and pointed to Dashboard Locations for completed tax transaction reports (L16, L214–218).
- The guide reported marketplace facilitator laws in every state and territory with a sales tax and in DC. Facilitators generally had to collect and remit on behalf of third-party sellers, with registration, reporting and filing obligations determined by each region’s laws (L220–222).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-united-states-2026-12-29|December 29, 2026 · Collect tax in the United States]]

- [[raw/stripe-tax-supported-countries-united-states-2026-11-07|tax/supported-countries/united-states · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-united-states-collect-tax-2026-11-07|tax/supported-countries/united-states/collect-tax · 2026-11-07]] — Stripe Tax calculation, collection, and reporting across the 50 US states, the District of Columbia, and Puerto Rico
  - Alabama `?tax-jurisdiction-united-states=alabama` (uncollected)
  - Alaska `?tax-jurisdiction-united-states=alaska` (uncollected)
  - Arizona `?tax-jurisdiction-united-states=arizona` (uncollected)
  - Arkansas `?tax-jurisdiction-united-states=arkansas` (uncollected)
  - California `?tax-jurisdiction-united-states=california` (uncollected)
  - Colorado `?tax-jurisdiction-united-states=colorado` (uncollected)
  - Connecticut `?tax-jurisdiction-united-states=connecticut` (uncollected)
  - Delaware `?tax-jurisdiction-united-states=delaware` (uncollected)
  - District of Columbia `?tax-jurisdiction-united-states=district-of-columbia` (uncollected)
  - Florida `?tax-jurisdiction-united-states=florida` (uncollected)
  - Georgia `?tax-jurisdiction-united-states=georgia` (uncollected)
  - Hawaii `?tax-jurisdiction-united-states=hawaii` (uncollected)
  - Idaho `?tax-jurisdiction-united-states=idaho` (uncollected)
  - Illinois `?tax-jurisdiction-united-states=illinois` (uncollected)
  - Indiana `?tax-jurisdiction-united-states=indiana` (uncollected)
  - Iowa `?tax-jurisdiction-united-states=iowa` (uncollected)
  - Kansas `?tax-jurisdiction-united-states=kansas` (uncollected)
  - Kentucky `?tax-jurisdiction-united-states=kentucky` (uncollected)
  - Louisiana `?tax-jurisdiction-united-states=louisiana` (uncollected)
  - Maine `?tax-jurisdiction-united-states=maine` (uncollected)
  - Maryland `?tax-jurisdiction-united-states=maryland` (uncollected)
  - Massachusetts `?tax-jurisdiction-united-states=massachusetts` (uncollected)
  - Michigan `?tax-jurisdiction-united-states=michigan` (uncollected)
  - Minnesota `?tax-jurisdiction-united-states=minnesota` (uncollected)
  - Mississippi `?tax-jurisdiction-united-states=mississippi` (uncollected)
  - Missouri `?tax-jurisdiction-united-states=missouri` (uncollected)
  - Montana `?tax-jurisdiction-united-states=montana` (uncollected)
  - Nebraska `?tax-jurisdiction-united-states=nebraska` (uncollected)
  - Nevada `?tax-jurisdiction-united-states=nevada` (uncollected)
  - New Hampshire `?tax-jurisdiction-united-states=new-hampshire` (uncollected)
  - New Jersey `?tax-jurisdiction-united-states=new-jersey` (uncollected)
  - New Mexico `?tax-jurisdiction-united-states=new-mexico` (uncollected)
  - New York `?tax-jurisdiction-united-states=new-york` (uncollected)
  - North Carolina `?tax-jurisdiction-united-states=north-carolina` (uncollected)
  - North Dakota `?tax-jurisdiction-united-states=north-dakota` (uncollected)
  - Ohio `?tax-jurisdiction-united-states=ohio` (uncollected)
  - Oklahoma `?tax-jurisdiction-united-states=oklahoma` (uncollected)
  - Oregon `?tax-jurisdiction-united-states=oregon` (uncollected)
  - Pennsylvania `?tax-jurisdiction-united-states=pennsylvania` (uncollected)
  - Puerto Rico `?tax-jurisdiction-united-states=puerto-rico` (uncollected)
  - Rhode Island `?tax-jurisdiction-united-states=rhode-island` (uncollected)
  - South Carolina `?tax-jurisdiction-united-states=south-carolina` (uncollected)
  - South Dakota `?tax-jurisdiction-united-states=south-dakota` (uncollected)
  - Tennessee `?tax-jurisdiction-united-states=tennessee` (uncollected)
  - Texas `?tax-jurisdiction-united-states=texas` (uncollected)
  - Utah `?tax-jurisdiction-united-states=utah` (uncollected)
  - Vermont `?tax-jurisdiction-united-states=vermont` (uncollected)
  - Virginia `?tax-jurisdiction-united-states=virginia` (uncollected)
  - Washington `?tax-jurisdiction-united-states=washington` (uncollected)
  - West Virginia `?tax-jurisdiction-united-states=west-virginia` (uncollected)
  - Wisconsin `?tax-jurisdiction-united-states=wisconsin` (uncollected)
  - Wyoming `?tax-jurisdiction-united-states=wyoming` (uncollected)
