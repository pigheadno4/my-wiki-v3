---
title: "Stripe — Manual tax rates, reporting and legacy migration"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/tax-rates"
raw_files:
  - "stripe-tax-tax-rates-2026-12-29.md"
  - "stripe-tax-tax-rates-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Tax rates

Merchants define and apply manual tax rates to invoices, subscriptions and one-time Checkout payments. Stripe does not automatically assign them. The December 29 guide invites readers to sign up for notification when manual tax rules are ready.

- Create rates with `display_name`, `inclusive` and `percentage` of up to four decimal places. For dynamic Checkout rates, some countries including the US require `state` alongside `country`. Explicit invoice line rates replace invoice defaults for that line (L41–53, L87).
- For new invoices and subscriptions, migrate from deprecated `tax_percent` to tax rates. Stripe described automatic conversion of existing uses to `default_tax_rates`. Add missing names and jurisdictions in the Dashboard to improve invoice labels and reporting. For remittance, reconcile paid amounts in the line item tax export with refunds in the invoice totals export (L208–242, L246).

> [!warning] Contradiction
> The December guide directs readers to replace and archive rates to change `percentage`, `country` or `state` (L53). The earlier November Update Tax Rate reference listed `country` and `state` as optional update parameters. Whether those two fields can be changed remains unresolved.
>
> The mixed-tax discount instructions multiply the discounted amount by the inclusive rate (L183). The table instead uses `PostDiscount - PostDiscount / (1 + TaxRate)` and shows 0.21 USD included in 4.50 USD at 5% (L189–190).

On November 7, 2026, readers could submit an email to request manual tax rules preview access (L13–23). On December 29, 2026, the guide described rules as under development and offered notification when ready using the same registration identifier (L259–269). Both captures recommended manual rates for fixed rates or providers without native integrations and retained the ten-rate limit per invoice line (November L25, L99 and December L13, L87).

Evidence — [[raw/stripe-tax-tax-rates-2026-12-29|Tax rates, December 29]] · Create tax rates through the API (L25–53), Use multiple tax rates (L85–95), Tax reporting and remittance (L196–211), Migrate to tax rates (L213–257), Get notified about manual tax rules (L259–269).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how merchants defined and applied manual tax rates to invoices, subscriptions and one-time Checkout payments. It covered invoice calculations, remittance reporting and migration from deprecated tax fields. Stripe did not automatically assign these manual rates.

## Key takeaways and detail locators

- The guide recommended Tax Rates for fixed sets of rates or providers without a native integration. It directed merchants using providers such as Avalara or Anrok to their native integrations for automatic subscription and invoice calculations. A separate manual tax rules preview invited access requests by email (L9–27).
- Merchants could manage a small catalog in the Dashboard or create rates through the API. The guide linked separately to [one-time Checkout payments](https://docs.stripe.com/payments/checkout/taxes.md) and [Checkout subscriptions](https://docs.stripe.com/billing/taxes/collect-taxes.md?tax-calculation=tax-rates#adding-tax-rates-to-checkout). The subscription link selected the tax-rates variant without supplying its implementation here (L31–51).
- Creation required `display_name`, `inclusive` and `percentage`, with up to four decimal places for the percentage. Optional `country` supported dynamic Checkout rates based on billing or shipping address. Some countries, including the US, also required `state`. Customers could see `jurisdiction` on invoices but could not see `description` (L53–63).
- To change `percentage`, `country` or `state` without affecting existing invoices and subscriptions, the guide instructed merchants to create a replacement rate and archive the old one (L65).

> [!warning] Contradiction
> L65 described country and state as creation-only. The Stripe Tax concept records that the November Update Tax Rate reference listed both as optional update parameters. Whether they could be changed remained unresolved.

- Exclusive tax was added to the invoice subtotal to determine the total due, while inclusive tax was already included in the subtotal (L69–76).
- Customers marked `exempt` or `reverse` incurred no invoice tax. For inclusive rates, Stripe deducted the tax that would otherwise have applied. Reverse-charge invoices and receipt PDFs displayed “Reverse charge”. One-time Checkout payments recorded exemption status in Session `customer_details` (L78–95).
- An invoice line could have up to ten rates. Explicit line rates displaced invoice defaults for that line. The guide described `total_tax_amounts` as aggregating invoice tax by rate (L97–120).
- Only manual-rate invoices offered a Dashboard rounding choice. Merchants could round each line’s tax to the smallest currency unit before summing, or group unrounded taxable amounts by rate and round after applying each rate to its subtotal. Automatic Stripe Tax invoices summed tax amounts before rounding (L124–155).
- Discounts preceded exclusive tax. Inclusive tax was recalculated from the discounted price. In the mixed example, Stripe calculated exclusive tax on the discounted amount less included tax and added only exclusive tax to the discounted price (L157–197).

> [!warning] Contradiction
> L195 described multiplying the discounted amount by the inclusive rate to calculate included tax. The table used `PostDiscount - PostDiscount / (1 + TaxRate)` and showed 0.21 USD included in 4.50 USD at 5% (L201–204). The two methods disagree.

- The guide assigned remittance to the collecting business. For reporting, it directed merchants to sum paid amounts by rate from the Billing invoice line item tax export and reconcile refunds against the invoice totals export (L208–223).
- The guide identified `tax_percent`, `tax_info`, `tax_info_verification` and `business_vat_id` as deprecated. It reported automatic conversion of existing `tax_percent` uses into rates referenced through `default_tax_rates` on invoices and subscriptions. It described continued compatibility at capture time, including dynamic rate creation in a 15% example. Migrated rates lacking names and jurisdictions displayed “Tax” and could limit reporting. Merchants could add those details in the Dashboard (L225–254).
- For new [invoices](https://docs.stripe.com/invoicing/taxes/tax-rates.md) and [subscriptions](https://docs.stripe.com/billing/taxes/collect-taxes.md), the guide recommended fully migrating to tax rates. It separately directed readers to [Customer Tax IDs](https://docs.stripe.com/billing/customer/tax-ids.md) and described invoice and credit note PDF display, EU VAT validation through VIES and Australian ABN validation through the Australian Business Register (L227, L239, L256–269).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-tax-rates-2026-12-29|December 29, 2026 · Tax rates]]

- [[raw/stripe-tax-tax-rates-2026-11-07|tax/tax-rates · 2026-11-07]]
