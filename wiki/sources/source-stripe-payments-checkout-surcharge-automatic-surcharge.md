---
title: "Stripe — Collect automatic surcharges with Checkout Sessions"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/surcharge/automatic-surcharge"
raw_files:
  - "stripe-payments-checkout-surcharge-automatic-surcharge-2026-11-07.md"
tags: [stripe, surcharge]
---

## Overview

The November 7, 2026 Checkout guide describes a US-only private preview in which a third-party provider calculates surcharges using the customer’s card brand, funding type and issuing country. Access is by request. Cards and Apple Pay are supported. Transactions using other payment methods incur no surcharge.

## Key takeaways and detail locators

- Install and complete onboarding for a supported provider’s Stripe App through the Dashboard App Marketplace. The guide lists Yeeld and InterPayments. Merchants remain responsible for verifying provider calculations in every jurisdiction where they operate. (L41–45)
- Merchants must comply with applicable laws and network rules. Some jurisdictions prohibit surcharges. Where permitted, surcharges must stay within network limits and the cost of payment acceptance. Network obligations may include notification, consistent treatment, advance disclosure, separate receipt presentation and an opportunity to cancel or change payment methods before confirmation. Merchants bear losses and penalties for noncompliance. (L25–39)
- Create a Checkout Session in `payment` mode with `automatic_surcharge[enabled]=true` and an `automatic_surcharge[calculation_basis]`. Adaptive Pricing is incompatible. Set `Stripe-Version` to a preview API version. The example uses `2026-10-28.preview` and `success_url` without specifying `ui_mode`, billing address settings or Payment Element rendering. (L47–67)
- Choose `total_before_tax` for the pre-tax subtotal or `total_after_tax` for the tax-inclusive total. Stripe Tax automatic tax is compatible. Use `automatic_surcharge[tax_behavior]` to override inclusive or exclusive tax treatment. Manual tax rates are unsupported. (L69–80)
- After checkout, optionally retrieve the Session to inspect `automatic_surcharge.status`. `complete` means the surcharge was calculated and `failed` means it could not be applied. These values describe surcharge calculation, not payment success. When calculation is complete, `surcharge_cost` reports the subtotal, tax and total. (L82–84)

## Related

- [[stripe]]
- [[stripe-surcharge]]

## Raw Sources

- [[raw/stripe-payments-checkout-surcharge-automatic-surcharge-2026-11-07|payments/checkout/surcharge/automatic-surcharge · 2026-11-07]]
