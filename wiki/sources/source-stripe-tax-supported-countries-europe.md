---
title: "Stripe — Tax in Europe outside the EU"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries/europe"
raw_files:
  - "stripe-tax-supported-countries-europe-2026-12-29.md"
  - "stripe-tax-supported-countries-europe-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Tax in Europe

Businesses can use Stripe Tax to calculate, collect and report tax in supported European countries outside the EU. To download completed tax transactions, open Dashboard **Tax** and select **Quick actions** > **Export transactions**.

- Norway, Switzerland, Liechtenstein and the United Kingdom support locally based businesses and domestic and cross-border calculations across assigned product tax codes. Elsewhere in supported non-EU Europe, collection requires a remote seller without physical presence there, and calculation covers only digital products sold by remote sellers (L11, L25–27).
- Registration rules vary by country. Stripe monitors thresholds only for sales outside the business’s home country. After registering with a country, add the registration in Dashboard **Locations** to start collecting there (L15–19).

On November 7, 2026, the guide directed businesses to **Locations** for completed tax transaction reports (L50). On December 29, 2026, it specified itemized and summarized exports under **Tax** > **Quick actions** > **Export transactions** and linked to instructions for completing the download and choosing a report (L50–57). Both captures retained **Locations** for adding registrations and the same remote-seller and digital-product limits (L11, L19, L27 in both).

Evidence — [[raw/stripe-tax-supported-countries-europe-2026-12-29|Tax in Europe, December 29]] · December 29, 2026 · Report and file your taxes (L46–57), especially the export steps and report selection links (L50–57).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described Stripe Tax calculation, collection and reporting in supported European countries outside the EU. Coverage depended on the country, the seller’s physical presence and the product tax code.

## Key takeaways and detail locators

- In Norway, Switzerland, Liechtenstein and the United Kingdom, Stripe supported collection for locally based businesses and calculation for domestic and cross-border sales across all assigned product tax codes. In other supported non-EU European countries, collection required a remote seller with no physical presence there, and calculation covered only digital products sold by remote sellers. Stripe used the assigned product tax code to distinguish electronically delivered goods and services from physical goods (L11, L25–27).
- Registration rules varied by country. The guide linked to separate country registration resources and EU coverage (L9, L15). Stripe monitored thresholds only for sales outside the business’s home country. The Dashboard’s **Needs attention** tab showed potential obligations, and Stripe described email and Dashboard alerts when registration was needed (L17).
- After registering with a country, the business had to add its registration in Dashboard **Locations** to start collecting tax there (L19).
- For domestic sales, where the business and customer were in the same country, Stripe assumed most goods and services were taxable unless the tax authority specifically exempted them (L29–31).
- Cross-border sales involved a customer in another country or goods shipped between countries. Calculation considered the business and customer locations, registrations added to Stripe, where the activity occurred, the product type determined by its tax code and whether the customer was an individual or a business (L33–44).
- Taxually, Marosa and Hands-off Sales Tax (HOST) offered filing assistance through real-time tax transaction data synchronization. Dashboard **Locations** provided reports of completed tax transactions. Neither synchronization nor a transaction report established that a return had been filed (L46–50).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-europe-2026-12-29|December 29, 2026 · Tax in Europe]]

- [[raw/stripe-tax-supported-countries-europe-2026-11-07|tax/supported-countries/europe · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-supported-countries-europe-collect-tax-2026-11-07|tax/supported-countries/europe/collect-tax · 2026-11-07]] — Collect tax in European countries outside the EU by jurisdiction
  - Albania `?tax-jurisdiction-europe=albania` (uncollected)
  - Belarus `?tax-jurisdiction-europe=belarus` (uncollected)
  - Bosnia and Herzegovina `?tax-jurisdiction-europe=bosnia-and-herzegovina` (uncollected)
  - Iceland `?tax-jurisdiction-europe=iceland` (uncollected)
  - Moldova `?tax-jurisdiction-europe=moldova` (uncollected)
  - Montenegro `?tax-jurisdiction-europe=montenegro` (uncollected)
  - North Macedonia `?tax-jurisdiction-europe=north-macedonia` (uncollected)
  - Norway `?tax-jurisdiction-europe=norway` (uncollected)
  - Russia `?tax-jurisdiction-europe=russia` (uncollected)
  - Serbia `?tax-jurisdiction-europe=serbia` (uncollected)
  - Switzerland and Liechtenstein `?tax-jurisdiction-europe=switzerland-and-liechtenstein` (uncollected)
  - Ukraine `?tax-jurisdiction-europe=ukraine` (uncollected)
  - United Kingdom `?tax-jurisdiction-europe=united-kingdom` (uncollected)
