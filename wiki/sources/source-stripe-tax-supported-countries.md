---
title: "Stripe — Tax supported countries"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/supported-countries"
raw_files:
  - "stripe-tax-supported-countries-2026-12-29.md"
  - "stripe-tax-supported-countries-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Countries supported by Stripe Tax

Check where your business can be based separately from where Stripe Tax can calculate tax on customer sales. The December 29, 2026 guide also describes a private-preview fallback for unsupported jurisdictions.

- Check the destination’s tax type and support date. All PTCs allows any supported product tax code. Digital-only destinations cover electronically delivered nonphysical items or services and require a digital product tax code for calculation (L36–41, L43–150).
- For the private preview, define manual rules for unsupported regions and enable automatic tax. When the customer’s address is in an unsupported jurisdiction, Stripe automatically applies a rule matching the customer’s location and product tax code (L152–154).

On November 7, 2026, the guide invited readers to submit an email address for manual tax rules preview access (L16–26). On December 29, 2026, it omitted that invitation and documented how to configure and trigger the private-preview fallback (L14–18, L152–154). The product restrictions, location criteria and entire country table stayed the same (November 7 L48–162, December 29 L36–150).

Evidence — [[raw/stripe-tax-supported-countries-2026-12-29|Countries supported by Stripe Tax, December 29]] · Supported countries L32–41, L43–150 and Manual rules as a fallback L152–154

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide listed Stripe Tax calculation coverage by jurisdiction, distinguishing where a business could be based from where it could sell to customers. Each entry identified eligible product types, applicable tax types and the date support began. The snapshot did not establish current availability or individual account eligibility.

## Key takeaways and detail locators

- **Product coverage.** All PTCs allowed any supported product tax code. Digital products covered electronically delivered nonphysical items or services only. Stripe did not calculate tax in those locations for products without a digital product tax code (L46–49).
- **Location eligibility.** Every listed jurisdiction supported customer sales within its stated product scope. Business location eligibility was separate. South Africa, for example, covered all supported product codes for VAT on customer sales from October 1, 2023, while excluding businesses based there (L50–54, L141).
- **Country lookup.** The complete table gives country links, product coverage, tax types, both location columns and support dates from Albania through Zimbabwe (L53–162). Regional links appear at L28–36. The country links point to further guidance on registration, calculation, reporting and filing (L9–14, L42).
- **Tax types.** Canada listed GST and provincial taxes, Japan listed JCT, Hong Kong listed no tax, and the United States listed sales tax and some local taxes. All four supported both business and customer locations across all supported product codes from October 1, 2023 (L75, L96, L104, L157).
- **Digital-only destinations.** Ghana listed VAT, GET Fund Levy and NHIL from October 30, 2026. India listed IGST from April 14, 2025, and Malaysia listed service tax from October 1, 2023. All three supported customer sales and excluded locally based businesses (L93, L99, L113).
- **Shared country guide.** [Liechtenstein](https://docs.stripe.com/tax/supported-countries/europe/collect-tax.md?tax-jurisdiction-europe=switzerland-and-liechtenstein) and [Switzerland](https://docs.stripe.com/tax/supported-countries/europe/collect-tax.md?tax-jurisdiction-europe=switzerland-and-liechtenstein) shared a destination and listed VAT for all supported product codes with both location columns supported. Liechtenstein’s support began January 1, 2025, and Switzerland’s began October 1, 2023 (L110, L147).
- **Manual tax rules preview.** The guide invited readers to submit an email address to request preview access. It separately directed requests for missing countries or tax types to stripe-tax-support@stripe.com (L16–26, L44).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-2026-12-29|December 29, 2026 · Countries supported by Stripe Tax]]

- [[raw/stripe-tax-supported-countries-2026-11-07|tax/supported-countries · 2026-11-07]]
