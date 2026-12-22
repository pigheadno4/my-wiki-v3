---
title: "Stripe — Collect automatic surcharges with Checkout Sessions and the Payment Element"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/advanced/surcharge"
raw_files:
  - "stripe-payments-advanced-surcharge-2026-11-07.md"
tags: [stripe, surcharge]
---

## Overview

The November 7, 2026 guide documents private-preview automatic surcharges for US Checkout Sessions in `payment` mode using the web Payment Element. A third-party provider calculates the surcharge based on card details, including brand, funding type and issuing country. The integration requires a preview API version and onboarding with Yeeld or InterPayments. Cards and Apple Pay are supported. Merchants remain responsible for compliance.

## Key takeaways and detail locators

- **Before you begin** — Set the `Stripe-Version` header to a preview API version when initializing the Stripe client. The preview supports only the United States and `payment` mode. Unsupported payment methods receive no surcharge. Adaptive Pricing, the Address Element and the Express Checkout Element are incompatible.
- **Install a surcharge provider app** — Install Yeeld or InterPayments from the Dashboard App Marketplace and complete onboarding. Merchants must verify that their provider calculates surcharges in compliance with applicable laws and network rules in each jurisdiction where they operate.
- **Compliance requirements** — Some jurisdictions prohibit surcharging. Where permitted, the surcharge must stay within both applicable network limits and the merchant’s cost of payment acceptance. Depending on the jurisdiction and network, obligations may include notifying the acquirer or network, applying surcharges consistently, conspicuously disclosing costs before purchase, itemizing the surcharge on the receipt and allowing cancellation or a different payment method after disclosure and before confirmation. Merchants bear responsibility for fines, penalties and losses from noncompliance.
- **Configure your Checkout Session to collect surcharge** — Set `automatic_surcharge[enabled]=true`, supply `automatic_surcharge[calculation_basis]` and set `billing_address_collection=auto`. The creation example uses `ui_mode=elements` and `2026-10-28.preview`.
- **Calculation basis** — `total_before_tax` uses the subtotal before taxes. `total_after_tax` uses the total including taxes.
- **Tax compatibility** — Stripe Tax automatic tax is compatible. Use `automatic_surcharge[tax_behavior]` to override inclusive or exclusive tax treatment. Manual tax rates are unsupported.
- **Configure the Payment Element** — Keep `fields.billingDetails` at its `auto` default so Stripe can select the required fields. Setting `fields.billingDetails.address` to `never` prevents billing address collection and surcharge calculation.
- **Render the surcharge amount** — Read `total.surcharge` through React’s `useCheckout` hook or the JavaScript Session object to display the amount. Read `surcharge` for the computation status.
- **Optional: Check the response** — After the customer completes checkout, retrieve the Checkout Session. `automatic_surcharge.status` reports `complete` for a successful calculation or `failed` when the surcharge could not be applied. When complete, `surcharge_cost` provides `amount_subtotal`, `amount_tax` and `amount_total`. These statuses describe surcharge calculation, not payment success or failure.
- **Test your integration** — Stripe recommends using test cards before going live to verify billing address collection, surcharge calculation and display.

> [!warning] Contradiction
> The public-preview table, manual amount and version guidance in [[stripe-surcharge]] concern PaymentIntents. The separate US Checkout Sessions guide describes provider-calculated automatic surcharges for the web Payment Element in private preview.

## Related

- [[stripe]]
- [[stripe-surcharge]]

## Raw Sources

- [[raw/stripe-payments-advanced-surcharge-2026-11-07|payments/advanced/surcharge · 2026-11-07]]
