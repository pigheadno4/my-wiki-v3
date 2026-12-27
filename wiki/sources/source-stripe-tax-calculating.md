---
title: "Stripe — Calculate tax"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/calculating"
raw_files:
  - "stripe-tax-calculating-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how Stripe Tax calculated sales tax, VAT and GST across supported payment methods, including Apple Pay and Google Pay. It covered registration, transaction locations, product type, customer status, reverse charges, discounts, rounding and jurisdictional breakdowns.

## Key takeaways and detail locators

- Stripe calculated tax only in jurisdictions where the business had an active tax registration. Without a registration in the customer’s location, the calculation returned zero tax. (L11–24)
- Stripe used one customer address as the destination and generally used the business’s head office as the origin. Businesses shipping goods from elsewhere could supply the actual ship-from address only through the Stripe Tax API. (L28–36)
- A supplied performance address determined the place of taxation for physical goods, services and events. Businesses could provide it on line items through the Tax Calculations API, Checkout Sessions, Payment Intents, Payment Links and invoices, or set it on a Dashboard product for eligible tax codes. Some codes required it, digital product codes excluded it, and unrecognized addresses caused a calculation error. Business and customer addresses still mattered when assessing possible reverse charges. (L40–48)
- Discounts reduced the taxable subtotal without changing the rates. Tax API users had to calculate the discount before sending the request. (L52–60)
- Stripe retained precision during calculation and rounded amounts to collect half up to the smallest currency unit. For automatic tax, it grouped amounts by applicable rate before rounding, then allocated the rounded tax back to line items. A line could receive a one-unit adjustment to reconcile the total. (L64–66)
- In the guide’s tax-inclusive example, a 79.20 EUR charge comprised a 66.55 EUR subtotal and 12.65 EUR tax. The rounded figures implied 19.01% even though Stripe applied 19%. (L68–75)
- Stripe calculated and recorded tax by jurisdiction and applied all applicable taxes simultaneously. Display order followed jurisdiction level, tax amount and jurisdiction name, without indicating priority. Invoices could combine taxes of the same type into one rate. The guide directed readers to the itemized report for one row per line item per jurisdiction. (L79–81)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-calculating-2026-11-07|tax/calculating · 2026-11-07]]
