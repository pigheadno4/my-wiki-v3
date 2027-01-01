---
title: "Stripe Billing Discount Calculation Extension"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/discount-calculation"
raw_files:
  - "stripe-billing-scripts-discount-calculation-2026-12-29.md"
  - "stripe-billing-scripts-discount-calculation-2026-11-07.md"
tags: [stripe, billing, scripts, coupons, discounts]
---

## December 29, 2026 · Customize discount calculations

Stripe lets you create a custom coupon without requesting preview access, using an available Stripe-authored script or your own calculator. Customer portal cancellation offers display the coupon’s name and duration, with Stripe calculating the discount after application.

- For your own script, use `commerce.discount_calculation`, complete upload review and install the app where you create the coupon. Configure it during coupon creation instead of activating it on the Billing customizations page. Stripe approval is required before live installation and use. Verify the resulting subscription invoice in a sandbox before live use.
- Return one discount from zero through `grossAmount.amount` in `grossAmount.currency` using SDK decimal precision. Stripe falls back to zero on script failure and does not retry. Custom coupons cannot be used in portal subscription-update confirmation flows or as retention offers on subscriptions with active prebilling.

November 7, 2026 invited early-access requests and excluded Customer Portal retention coupons (lines 9–19, 66). December 29, 2026 says no preview request is needed, specifies review, installation and coupon-level configuration, and documents cancellation retention offers with exceptions (lines 9, 36–38, 295–307). Both captures allow extension-backed custom coupons on quotes, recalculate the discount for the resulting invoice or subscription on acceptance, and specify zero fallback without retry on calculator failure (November lines 70–74, 253 and December lines 61–65, 244).

Evidence — [[raw/stripe-billing-scripts-discount-calculation-2026-12-29|Customize discount calculations, December 29]] · December 29, 2026 lines 9, 36–38, 53–65, 234–244, 257–293 and 295–307

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide provides an early-access request for [[stripe-billing-scripts|Discount Calculation extensions]]. A `custom` coupon can use an extension instead of a fixed amount or percentage calculator. The extension can use the supplied line items, product or price data, customer metadata, and configuration to compute one discount against the gross amount (raw lines 7–40 and 164–215).

The guide requires a sandbox for development and testing and lists the Stripe CLI, Node.js, pnpm and Stripe Apps CLI plugins for building extensions. Test in the sandbox before activating for live invoices (raw lines 52–59 and 255–266).

## Calculator contract and failure handling

Implement `computeDiscounts` to return `discount.amount.amount` and `discount.amount.currency`. Use Decimal precision. The amount must be non-negative, no larger than the gross amount, and in the same currency. Return zero when ineligible or when configuration cannot apply. Keep the calculation deterministic with request, configuration and context alone. The guide says the script cannot call the network or read external state (raw lines 148–176, 243–253 and 302–308).

The general fallback notice says Stripe returns to standard functionality for the failed operation. The Discount Calculation validation section specifies zero discount on failure and no retry of failed calculator requests (raw lines 32–36 and 243–253).

## Configure a coupon and apply it to a quote

Create a `custom` coupon in the Dashboard or via the Coupons API. For the API, set `type=custom` and `custom.extension.id` to the installed `extnpro_` extension ID. You can set `custom.extension.version` to its semantic version and `custom.configuration` for required values. The app ID and `commerce.discount_calculation` extension-point ID are separate identifiers (raw lines 268–300).

Extension-backed custom coupons can apply to a Quote through `discounts` or the Dashboard. Acceptance recalculates the discount for the resulting subscription or invoice. Legacy script-backed coupons are excluded from the Quote path, and extension-backed coupons cannot attach directly to Quote line items (raw lines 70–74). The extension cannot change the invoice item set or base prices. The guide also excludes multiple custom coupons on one Subscription, direct Customer attachment, Customer Portal retention coupons and direct invoice item-level discounts. It says Stripe distributes the calculated discount evenly across invoice items (raw lines 61–68).

## Related Pages

- [[stripe-billing-scripts]] — Script application and extensions.
- [[stripe-subscriptions-coupons]] — Standard coupons and promotion codes.
- [[stripe-billing-quotes]] — Quote lifecycle.
- [[stripe-apps]] — Stripe App packaging and configuration.

## Raw Sources

- [[raw/stripe-billing-scripts-discount-calculation-2026-12-29|December 29, 2026 · Customize discount calculations]]

- [[raw/stripe-billing-scripts-discount-calculation-2026-11-07|Stripe guide captured November 7, 2026]]
