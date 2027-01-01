---
title: "Stripe-Authored Discount Calculation Scripts"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation"
raw_files:
  - "stripe-billing-scripts-stripe-authored-discount-calculation-2026-12-29.md"
  - "stripe-billing-scripts-stripe-authored-discount-calculation-2026-11-07.md"
tags: [stripe, billing, coupons, discounts, scripts]
---

## December 29, 2026 · Discount calculation

Stripe’s December 29, 2026 guide says you can create custom coupons without requesting preview access. Choose a Stripe-authored calculator for a capped percentage, a quantity promotion or a fixed or percentage discount on selected Prices.

Review the custom coupon limitations. Stripe-authored scripts require no app upload. In the Dashboard, choose **Custom**, select an available Stripe-authored script and wait for any installation to finish before configuring it. The API installs the script’s app if needed when you create the coupon with `type=custom`, `custom.extension.id` and `custom.configuration`. Apply the coupon to a sandbox subscription and verify the invoice discount before live use.

- The percentage cap must match the invoice currency or no discount applies. Quantity promotions match exact, case-sensitive Product metadata, combine lines per Product and discount the cheapest eligible units first. `purchase_quantity` must be an integer of at least 0 and `free_quantity` an integer of at least 1.
- Price targeting requires exact, case-sensitive Price metadata. A fixed invoice-currency amount applies once per matching line, capped at its subtotal and collectively at the invoice total. Percentage discounts use matching line subtotals and are summed for the invoice. API percentages are fractions between 0 and 1 and monetary amounts use currency minor units.

You are responsible for correct configuration. In preview, if customization fails or causes harm, Stripe may revert to standard functionality, pause subscription processing or both.

November 7, 2026 invited readers to request early access by email and described coupon creation without installation or sandbox verification instructions (lines 9–19, 27–40). December 29, 2026 says no preview request is needed, explains Dashboard and automatic API installation for Stripe-authored scripts, and directs readers to check a sandbox subscription invoice before live use (lines 9, 19–37). The configuration warning, API fields and four calculation rules remain unchanged (November 7 lines 23–25, 40, 44, 94–96, 142, 186 and December 29 lines 13–15, 33, 41, 91–93, 139, 183).

Evidence — [[raw/stripe-billing-scripts-stripe-authored-discount-calculation-2026-12-29|Discount calculation, December 29]] · December 29, 2026 lines 9–15 and 17–37 for access, warnings and coupon creation, 39–69 for percentage caps, 89–135 for quantity promotions, 137–170 and 181–211 for Price targeting.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-scripts-stripe-authored-discount-calculation-2026-12-29|December 29, 2026 · Discount calculation]]

- [[raw/stripe-billing-scripts-stripe-authored-discount-calculation-2026-11-07|Stripe guide captured November 7, 2026]]
