---
title: "Stripe — Adaptive Pricing and Stripe Tax"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/calculating/adaptive-pricing"
raw_files:
  - "stripe-tax-calculating-adaptive-pricing-2026-12-29.md"
  - "stripe-tax-calculating-adaptive-pricing-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Adaptive Pricing and Stripe Tax

With Adaptive Pricing, Stripe Tax calculates indirect tax on the original product price and excludes the conversion fee. Tax calculation, reporting and invoicing use the integration currency before conversion for customer display. The guide excludes 1099-K reporting.

- Tax liability arises when the transaction is created. With `defaults.tax_behavior` set to `inferred_by_currency`, the original `Price` currency determines whether tax is included or added. Customers can pay in their local currency or the integration currency.
- The taxing jurisdiction determines the filing currency. For German VAT in the example, convert USD tax to EUR using local tax authority or European Central Bank rates. The New York sales tax example requires no filing conversion. Stripe Tax bases refund reversals on the original `Price` currency and amount. Allow for conversion and accumulated rounding differences when reconciling local-currency receipts.

On November 7, 2026, the German tax-exclusive example showed 17.90 EUR in VAT and a 112.66 EUR total (L38–48). On December 29, 2026, it corrected those figures to 18.00 EUR and 112.76 EUR (L38–48). Both captures use 19 USD in VAT, 0.9476 EUR per USD for display and 0.92 EUR per USD for filing, yielding 17.48 EUR for filing (both L26, L38–48, L68).

Evidence — [[raw/stripe-tax-calculating-adaptive-pricing-2026-12-29|Adaptive Pricing and Stripe Tax, December 29]] · L9–22, L26–48, L66–72, L108–128, L130–143

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Stripe Tax calculated and reported indirect taxes such as VAT and sales tax with Adaptive Pricing. Tax calculation, reporting and invoicing used the original integration currency before customer-facing conversion. The guide excluded 1099-K reporting.

## Key takeaways and detail locators

- Stripe Tax assessed the original product price when the transaction was created and excluded the currency conversion fee from the taxable amount. Adaptive Pricing converted the price and tax for display, and customers could pay in their local currency or the integration currency (L9–22, L110–116).
- The examples used a New York business selling a 100 USD product to a customer in Germany. The illustrative presentment rate was 0.9476 EUR per USD, including the conversion fee. The filing example used 0.92 EUR per USD (L26).
- Where German VAT at 19% applied, the report recorded tax in USD and filing amounts in EUR. The guide specified local tax authority or European Central Bank rates for VAT reporting. Where New York sales tax at 4% applied, filing remained in USD without conversion despite EUR presentment. Both scenarios illustrated inclusive and exclusive prices (L28–68, L70–108).

> [!warning] Contradiction
> The German tax-exclusive example listed 17.90 EUR in tax and a 112.66 EUR total. At the stated rate, 19 USD × 0.9476 gives 18.0044 EUR, or 18.00 EUR rounded to cents. Adding that to 94.76 EUR gives 112.76 EUR (L39–44).

- Refund tax reversals used the original `Price` currency and amount. Reconciling tax reports against presentment-currency receipts required accounting for conversion and potentially accumulated rounding differences (L118–128).
- With the `Automatic` default (`defaults.tax_behavior` set to `inferred_by_currency`), the original `Price` currency determined whether tax was included or added. The 10% example showed exclusive USD prices and inclusive EUR prices even when customers paid in the other currency (L130–143).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-calculating-adaptive-pricing-2026-12-29|December 29, 2026 · Adaptive Pricing and Stripe Tax]]

- [[raw/stripe-tax-calculating-adaptive-pricing-2026-11-07|tax/calculating/adaptive-pricing · 2026-11-07]]
