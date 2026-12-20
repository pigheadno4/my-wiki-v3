---
title: "Stripe-Authored Discount Calculation Scripts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation"
raw_files:
  - "stripe-billing-scripts-stripe-authored-discount-calculation-2026-11-07.md"
tags: [stripe, billing, coupons, discounts, scripts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide offers early access to prebuilt [[stripe-billing-scripts|Discount Calculation scripts]]. In preview, Stripe reserves the right to default to standard functionality, pause subscription processing, or both if customization fails or causes harm (raw lines 7–25).

## Custom coupon setup

Choose **Custom** when creating the coupon in the Dashboard, select a Discount calculator, and set its configuration. The API route uses `POST /v1/coupons`, `type=custom`, `custom.extension.id` and `custom.configuration`. Separate cURL fixtures give the form encoding. Percentages in the examples use fractions from 0 to 1, and configured money amounts use the currency's minor unit (raw lines 27–72, 159–173 and 201–214).

## Prebuilt calculator behavior

- **Percent off up to maximum** applies a percentage to the invoice total and caps it at a configured monetary amount. The maximum must match invoice currency. The guide says a mismatch yields no discount (raw lines 42–61).
- **BOGO and quantity promos** matches exact, case-sensitive Product metadata. It combines quantities across invoice lines for the same eligible product and discounts the cheapest eligible units first. Purchase quantity can be zero and free quantity must be at least one. The thresholds apply independently per eligible Product (raw lines 92–138).
- **Price-targeted amount off** uses exact, case-sensitive Price metadata. Apply the configured invoice-currency amount once per matching line, capped at that line's subtotal and with the combined amount capped at the invoice total (raw lines 140–182).
- **Price-targeted percent off** uses exact, case-sensitive Price metadata. The script sums the discounts computed from matching lines' subtotals and applies the combined amount to the invoice (raw lines 184–223).

The Price-targeted examples illustrate the calculation. The guide leaves the resulting line allocations and display unspecified.

## Related Pages

- [[stripe-billing-scripts]] — Billing Script families and custom coupon routes.
- [[source-stripe-billing-scripts-discount-calculation]] — Typed calculator and Quote support for extension-backed coupons.
- [[source-stripe-billing-scripts-stripe-authored]] — Stripe-authored catalog.
- [[source-stripe-subscriptions-coupons#Other discount routes and scripts]] — Separate coupon routes.
- [[stripe-subscriptions-coupons]] — Standard subscription coupons and promotion codes.

## Raw Sources

- [[raw/stripe-billing-scripts-stripe-authored-discount-calculation-2026-11-07|Stripe guide captured November 7, 2026]]
