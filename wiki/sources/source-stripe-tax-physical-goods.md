---
title: "Stripe — Tax for physical goods"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/physical-goods"
raw_files:
  - "stripe-tax-physical-goods-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described Stripe Tax setup for shipped and in-person physical goods sales, including product classification, pickup eligibility, shipping origins, retail delivery fees and cross-border registration choices.

> [!warning] Contradiction
> The November 7, 2026 physical goods guide used **less than 150 EUR** for IOSS (L43). The [[source-stripe-tax-registering|registration guide]] (L228) and [[source-stripe-tax-supported-countries-european-union|EU guide]] (L66, L82, L141) included consignments worth **exactly 150 EUR**. The captures disagree at the boundary.

## Key takeaways and detail locators

- Coverage extended to supported countries marked **All PTCs**. The guide listed over 400 physical goods product tax codes. **General - Tangible Goods** (`txcd_99999999`) suited most goods, with more specific physical goods codes available for distinct tax treatments (L13–15).
- Setup covered registrations, automated filing, sales-volume threshold monitoring, product codes and shipping settings. Merchants shipping from locations other than their head office were directed to configure those origins through the API (L19–21).
- For each eligible pickup or in-store line item, merchants could use the store address as the performance location only when the customer received the goods there and the product code marked `performance_location` as `optional`. In-person purchases shipped to the customer used the ship-to address, with ship-from information where applicable (L25–27).
- In Colorado and Minnesota, merchants subject to retail delivery fees were directed to add a separate fee registration alongside their standard sales tax registration. Delivery of taxable goods triggered the flat fee even with free shipping (L35).
- Common EU registration choices included domestic registration for local sales, OSS for goods shipped between EU countries and IOSS for shipments into the EU worth less than 150 EUR. For the described OSS sales, businesses outside the EU could choose any destination EU country registration (L39–43).
- The guide described zero-rated exports as the general cross-border default. Local taxation could be required when the merchant acted as importer for customs purposes. For destination taxation in all EU countries, Australia, Switzerland, the UK, Japan, Norway, New Zealand, Singapore and the UAE, the guide specified an inbound goods registration that applied tax regardless of goods value (L47–57).
- For cross-border sales into Canada, a normal GST/HST registration enabled calculation, while a simplified registration did not. For goods shipped into the US, customer-location taxation applied by default when the merchant held sales tax registrations in the destination states (L59–61).
- WooCommerce, BigCommerce, Adobe Commerce and Magento connectors calculated platform sales tax and routed transactions back to Stripe Tax for reporting and filing. Off-Stripe imports centralized sales for threshold monitoring, reporting and automated filing. The Shopify app automatically imported transactions for reporting and filing (L65–69).
- EU cross-border B2B sales could require reverse charges. Applying zero VAT to those sales required collecting the customer's VAT number. The guide linked to Checkout tax ID collection, invoice display and the EXEMTAX app for exemption certificate management (L73–77).
- Merchants could customize taxability for special exemptions or local district rules. The Denver example described excluding an inapplicable tax through a non-taxable customization for the relevant administrative area and product codes (L81–84).

> [!warning] Contradiction
> The concept's general customer-address priority overlooks eligible physical goods pickup sales, where the guide allowed the store address as the performance location. Goods purchased in person and shipped to the customer used the ship-to address (L25–27).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-physical-goods-2026-11-07|tax/physical-goods · 2026-11-07]]
