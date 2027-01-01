---
title: "Stripe — Let donors help cover processing fees"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/fee-coverage"
raw_files:
  - "stripe-payments-checkout-fee-coverage-2026-12-29.md"
  - "stripe-payments-checkout-fee-coverage-2026-11-07.md"
tags: [stripe, checkout]
---

## December 29, 2026 · Let donors help cover processing fees

Eligible US nonprofits with private-preview access can enable optional processing-fee contributions when creating a Payment Link in the Stripe Dashboard. The Dashboard setting becomes read-only after creation.

- Fee coverage requires a US nonprofit Stripe account with MCC 8398 and supports one-time, card-only donations through Stripe-hosted Checkout, Embedded Checkout or Payment Links. API creation requires `2026-08-26.preview` or later and `fee_coverage[enabled]=true`. Link, Apple Pay and Google Pay depend on buyer and Session eligibility. (L7–9, L23, L37–41, L49–61, L82–94)
- Stripe preselects coverage and lets donors remove it. The fixed estimate uses US nonprofit pricing regardless of the account’s actual rate and excludes fees on the contribution itself. Discounted pricing is optional. (L27–31)
- The preview excludes Connect platform integrations, subscriptions, manual capture, automatic tax, invoice creation, promotion codes, Adaptive Pricing and automatic surcharge. (L43)

> [!warning] Contradiction
> Stripe Checkout’s Key Capabilities and Checkout vs Payment Links sections describe Adaptive Pricing as always enabled for Payment Links. The December 29, 2026 guide excludes Adaptive Pricing from fee coverage (L43) while supporting Payment Links (L45, L82–94). The guide does not explain how Stripe reconciles these conditions.

On November 7, 2026, Stripe ruled out Dashboard enablement and documented API creation for Payment Links (L43, L80–92). On December 29, 2026, Stripe documents Dashboard enablement for accounts with private-preview access only when creating a Payment Link. Choose the setting before creating the link because the Dashboard permits only viewing it afterward (L45). The API example retains the same endpoint and parameters (L82–94).

Evidence — [[raw/stripe-payments-checkout-fee-coverage-2026-12-29|Let donors help cover processing fees, December 29]] · Before you begin, L35–45. Create a Checkout Session and Add a custom disclosure, L47–80. Create a Payment Link, L82–94. Handle completed payments, Refund a donation and Test fee coverage, L96–113.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 private-preview guide describes how eligible US nonprofits can offer an optional processing-fee contribution on one-time donations through Stripe-hosted Checkout, Embedded Checkout or Payment Links.

## Key takeaways and detail locators

- Preview access requires a US Stripe account classified as an eligible nonprofit with MCC 8398. Creation requires API version `2026-08-26.preview` or later. Fee coverage is card-only, with Link, Apple Pay and Google Pay available when the buyer and Session qualify. (L7–13, L35–41)
- The preview excludes Connect platform integrations, subscriptions, manual capture, automatic tax, invoice creation, promotion codes, Adaptive Pricing and automatic surcharge. Fee coverage cannot be enabled in the Dashboard. (L43)

> [!warning] Contradiction
> The Checkout concept describes Adaptive Pricing as always enabled for Payment Links in both Key Capabilities and Checkout vs Payment Links. The November 7, 2026 private-preview guide excludes Adaptive Pricing from fee coverage (L43) while explicitly supporting fee coverage on Payment Links (L80–92). The guide does not explain how Stripe reconciles these conditions.

- Checkout preselects the contribution and updates the total when the donor adds or removes it. The default and calculation are fixed. Stripe estimates fees using the donation amount and US nonprofit pricing, regardless of the account’s actual rate. Discounted pricing is not required. The estimate excludes processing fees on the contribution itself. (L23–31)
- Set `fee_coverage[enabled]=true` at creation. The Checkout Session example uses `allowed_payment_method_types[0]=card` and `mode=payment`. The Payment Link example uses `payment_method_types[0]=card`. Both support an optional `fee_coverage[disclosure]` of up to 150 characters. The guide leaves tax deductibility unresolved and recommends consulting legal or tax advisers. (L47–65, L80–92)
- On a completed Session, `amount_total` includes both amounts when the donor accepts coverage. `fee_coverage_cost.amount_total` records the contribution alone in the smallest currency unit. If the donor declines, `fee_coverage_cost` is absent. The receipt separates the amounts, and the PaymentIntent lists `Fee coverage` in its amount details. (L94–98)
- A full refund includes fee coverage. For a partial refund, the nonprofit chooses the amount. Stripe does not automatically allocate it between the donation and contribution, and the original fee coverage amount stays unchanged. (L100–102)
- After preview access is granted, sandbox testing needs no additional configuration. The guide calls for checking both donor choices and their corresponding Session totals and fields. For custom donations, verify that coverage appears after the donor enters an amount. (L104–111)

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-fee-coverage-2026-12-29|December 29, 2026 · Let donors help cover processing fees]]

- [[raw/stripe-payments-checkout-fee-coverage-2026-11-07|payments/checkout/fee-coverage · 2026-11-07]]
