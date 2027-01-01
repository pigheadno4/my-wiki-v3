---
title: "Stripe — Register for sales tax, VAT, and GST"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/registering"
raw_files:
  - "stripe-tax-registering-2026-12-29.md"
  - "stripe-tax-registering-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Register for sales tax, VAT, and GST

Adding a registration to Stripe Tax enables tax calculation and collection for that location. Businesses first identify applicable jurisdictions and register with their tax authorities before collecting tax.

- Businesses can register directly and add the registration through the Dashboard or Registrations API. Stripe-assisted registrations appear automatically. The guide describes assistance for US jurisdictions outside the business’s location and through a Taxually account outside the US (L23–49).
- Active registrations cannot be paused. Before permanent expiration, confirm with the authority that collection is no longer required or will continue through other means. Restarting requires a new Stripe registration (L54–67).

> [!warning] Contradiction
> The December 29 guide mentions deleting and re-adding an active registration when rescheduling and warns about tax already collected (L69). The earlier November wiki entry reported that the Tax Registrations Update API prohibited deletion. The guide documents expiration and a new registration for temporary stops (L63–67).

> [!warning] Contradiction
> Both registration captures include packages worth exactly 150 EUR in the voluntary EU IOSS scheme for B2C imports from third countries (L228). The earlier wiki entry reported that the November 7 physical goods guide used less than 150 EUR (L43). The discrepancy at exactly 150 EUR remains unresolved by these captures.

November 7, 2026 described US nexus and home rule cities parenthetically and used passive wording for draft submission (L39, L86, L113). December 29, 2026 separates the definitions and directly tells the reader to submit the draft (L39, L86, L113). Both captures retain the same collection timing, expiration rules and Connect exceptions (L47–67, L115). The revised US tax descriptions separate the state requirement from the taxable items without changing either (both dates, L171–195).

Evidence — [[raw/stripe-tax-registering-2026-12-29|Register for sales tax, VAT, and GST, December 29]] · Track your registrations in the Dashboard, L31–93. Registration types, L95–278, including US home rule exceptions at L109–115 and EU IOSS at L224–228.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide distinguished registration with tax authorities from recording a registration in Stripe Tax to enable collection. It covered registration assistance, collection schedules, permanent expiration, Dashboard location statuses and regional registration types for the United States, European Union, Canada and other locations.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-physical-goods|physical goods guide]] used **less than 150 EUR** for IOSS (L43). The registration guide (L228) and [[source-stripe-tax-supported-countries-european-union|EU guide]] (L66, L82, L141) included consignments worth **exactly 150 EUR**. The captures disagree at the boundary.

## Key takeaways and detail locators

- **Registration responsibilities.** The guide described identifying applicable jurisdictions and registering with their authorities before collection. Requirements and processing times varied by jurisdiction. Some jurisdictions could require returns even when no tax was collected. Stripe recommended consulting a tax advisor about registration obligations (L13–23).
- **Registration assistance.** Businesses could register directly or request assistance through the Dashboard. The guide described Stripe assistance for US jurisdictions other than the business’s location and assistance through a Taxually account outside the US. Direct registrations required a separate Stripe entry. Registrations completed through Stripe appeared automatically in the Dashboard (L31–39).
- **Starting collection.** Businesses could add registrations through the Registrations API or Dashboard Locations tab. The Dashboard offered immediate collection for an active registration or scheduled collection on a future effective date, with an optional time. The final step was to confirm the rates and start collection (L41–50).
- **Ending collection.** Expiration stopped Stripe Tax collection for the location without automatically deregistering the business with local authorities. Before expiration, the guide instructed businesses to confirm with the relevant authority that collection was no longer required or would continue through other means. Businesses could end collection immediately if already deregistered or schedule a future end date. Expiration was permanent, and re-registration required a new Stripe entry (L54–63).
- **Pausing and rescheduling.** Active registrations could not be paused. A temporary stop required expiration and a new registration to restart collection. The guide warned that rescheduling an active registration by deleting and re-adding it could leave previously collected tax to handle. Scheduled start dates and registration end dates could be edited (L65–75).
- **Location status.** The Dashboard combined registration, setup and threshold information across potentially multiple registrations. **Collecting tax** required an active registration and complete setup. **Needs attention** could indicate an exceeded estimated threshold, incomplete setup such as a missing head office address or preset product tax code, or an unsubmitted draft. **Not collecting tax** could indicate expiration or no registration with a threshold still unmet or undetermined. **Issue** indicated an application problem, while **Registration in progress** meant a submitted application was being processed (L79–93).
- **United States.** The guide distinguished `state_sales_tax` from city-specific `home_rule_tax`. Custom and Express Connect accounts lacked separate home rule registrations, and their Colorado and Alaska state registrations included all jurisdictions in the respective state. Lease tax support covered only Chicago Lease Tax on Illinois transactions. Communications services tax covered applicable services in Kentucky and Florida. Colorado and Minnesota retail delivery fees covered motor vehicle deliveries involving taxable tangible personal property (L103–141).
- **Other US types.** Admissions tax used the event venue location instead of the customer’s delivery or billing address. The guide listed separate entertainment, gross receipts, hospitality, luxury, resort, tourism, parking and mass transit parking types. Digital excise tax concerned applicable Utah sales, while utility users tax required a separate registration for each supported California city where collection was needed (L143–207).
- **European Union.** Standard registration allowed either, both or neither of `small_seller` for home-country VAT on intra-EU B2C goods and digital services and `inbound_goods` for goods entering the EU from outside it. Voluntary `ioss` covered B2C imports from third countries in packages valued at 150 EUR or less. `oss_non_union` covered businesses outside the EU providing digital services across it. `oss_union` covered EU businesses making intra-EU B2C goods and services sales and could also cover non-EU businesses selling goods within the EU (L213–240).
- **Canada.** Federal `standard` registration applied regardless of establishment. The guide described `simplified` for businesses selling to Canadian customers without being established in Canada and `province_standard` for British Columbia, Saskatchewan, Manitoba and Quebec (L246–262).
- **Other locations.** The guide linked the [Other selector](https://docs.stripe.com/tax/registering.md?registrationTypeRegion=other#registration-types) for regions absent from the listed choices (L97). The captured Other section described `standard` with optional `inbound_goods` for inbound cross-border goods sales and `simplified` primarily for remote sellers, excluding US registrations (L264–278).

> [!warning] Contradiction
> The guide referred to deleting and re-adding an active registration when rescheduling (L69), while the concept’s Tax Registrations Update API entry described a prohibition on deletion. The guide separately documented permanent expiration and creation of a new registration to restart collection (L54–67).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-registering-2026-12-29|December 29, 2026 · Register for sales tax, VAT, and GST]]

- [[raw/stripe-tax-registering-2026-11-07|tax/registering · 2026-11-07]]
