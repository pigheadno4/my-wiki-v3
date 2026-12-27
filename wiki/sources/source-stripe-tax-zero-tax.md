---
title: "Stripe — Zero tax amounts and reverse charges"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/zero-tax"
raw_files:
  - "stripe-tax-zero-tax-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 Stripe Tax guide explained how to diagnose a zero tax amount using `taxability_reason`, how reverse charges and exemptions affected invoices and inclusive prices, and how excluded territories affected calculation and fees. A zero tax amount did not imply a zero transaction amount.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-tax-for-platforms|platform guide]] directed platforms to check the connected account’s active registration for a zero amount with `not_collecting` (L756–776). The zero-tax guide also identified an explicit Nontaxable product code (`txcd_00000000`) as a cause and advised checking it first (L55–60). The reason alone cannot establish that a registration is missing.

## Key takeaways and detail locators

- `not_collecting` could mean either no active registration in the customer’s jurisdiction or an explicit Nontaxable product code (`txcd_00000000`). The guide recommended checking the product code first. Registration and collection obligations varied by jurisdiction and could arise from physical presence or sales thresholds (L51–60, L76–82).
- `product_exempt` identified an exempt product, `customer_exempt` an exempt customer and `reverse_charge` a transaction where the customer accounted for VAT. `not_supported` indicated an unsupported country, territory or product in the relevant jurisdiction. `not_subject_to_tax` covered jurisdictions without a tax, transactions the country chose not to tax and sales outside the scope of tax (L61–67).
- `product_exempt_holiday` identified a US sales tax holiday. `portion_product_exempt` indicated a tier rule exempting part of the amount, potentially with multiple treatments or rates. `zero_rated` indicated a taxable transaction at a zero rate (L68–70).
- Depending on the jurisdiction, sellers typically could not reclaim related input VAT for exempt products but usually could for zero-rated products. Unless the merchant explicitly assigned `txcd_00000000`, Stripe Tax automatically determined exemption or zero rating (L84–91).
- Reverse charge was common in cross-border B2B services. The customer had to calculate and remit tax, while the seller identified reverse charge on the invoice and excluded tax from its total. Stripe Tax applied reverse charge automatically based on tax ID presence and the jurisdictions involved. Merchants could also set the customer’s reverse charge status through the API or Dashboard (L93–97).
- For both reverse charges and exempt customers, inclusive pricing kept the customer’s total unchanged. The unit price equaled the inclusive price when tax was zero and the inclusive price less tax when tax was positive (L99, L105).
- Customer exemption eligibility depended on jurisdiction. The guide instructed merchants to set exempt status in the Dashboard or set `Customer.tax_exempt` to `exempt` through the API and provide the customer ID when creating a subscription, invoice or Checkout Session. Stripe Tax did not validate exemption documentation. Merchants were responsible for determining and meeting any obligations to validate status and collect documentation (L101–107).
- Stripe Tax did not automatically calculate tax in the listed territories even with parent-country registration. That registration triggered Stripe Tax fees on transactions in those excluded territories. Where collection was necessary, the guide described merchant-defined manual fallback rates for cases where automatic tax could not calculate tax. Local tax treatment could differ from the parent country’s (L109–115).
- Stripe Tax identified territories from address country, postal, state or province codes. Ambiguity between an excluded territory and its parent country defaulted to the excluded territory. Ambiguity between multiple excluded territories returned a calculation error (L115–119).
- The November 2026 exclusions table listed Denmark (Faroe Islands, Greenland), Finland (Åland Islands), France (French Guyana, French Polynesia, Guadalupe, Martinique, Mayotte, New Caledonia, Reunion, Saint Barthélemy, Saint Martin, Saint Pierre and Miquelon, Wallis and Futuna), Greece (Mount Athos), Isle of Man (Isle of Man), Italy (Campione d’Italia, Livigno, Vatican City) and Monaco (Monaco) (L121–142).
- The same table listed the Netherlands (Bonaire, Curacao, Saba, Sint Eustatius, Sint Maarten), Norway (Jan Mayen, Svalbard), Portugal (Azores, Madeira), Spain (Ceuta, Melilla) and the United Kingdom (British Virgin Islands, Channel Islands including Guernsey and Jersey, Falkland Islands, Gibraltar) (L143–157).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-zero-tax-2026-11-07|tax/zero-tax · 2026-11-07]]
