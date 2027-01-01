---
title: "Stripe — Custom Coupons"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/script-coupons"
raw_files:
  - "stripe-billing-subscriptions-script-coupons-2026-12-29.md"
  - "stripe-changelog-basil-2025-04-30-script-coupons-2026-11-07.md"
  - "stripe-billing-subscriptions-script-coupons-2026-11-07.md"
tags: [stripe, billing, scripts, subscriptions, coupons]
---

## December 29, 2026 · Custom coupons

Stripe Billing users can calculate subscription or invoice discounts with a script coupon. Choose Stripe’s `Percentage off up to maximum` in the Dashboard or configure it through the API, then apply the coupon like a standard coupon.

- Script coupons exclude line-item coupons, Quotes and Customers. You can’t stack two script coupons.
- If you write your own script, verify its behavior and exclude proprietary or confidential information, including PII, and malicious code. Private-preview participants can submit packaged scripts for Stripe review. After approval, Stripe imports the script into your chosen sandbox and applies it in live mode after you verify it there.

On November 7, 2026, the interface declared `DiscountCalculationFunction<C>` while the sample used `ComputeDiscountsFunction` (lines 93–97, 169, 192). On December 29, 2026, the declaration uses `ComputeDiscountsFunction<C>` too (lines 81–85, 157, 180). The inputs, return type and validation rules stayed the same (November lines 94–97, 240–246 and December lines 82–85, 228–234).

Evidence — [[raw/stripe-billing-subscriptions-script-coupons-2026-12-29|Custom coupons, December 29]] · December 29, 2026 lines 29–66 for creation, application and limits, 72–104 for author responsibilities and the interface, 149–151 and 218–240 for private preview, testing and validation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Stripe-authored and custom discount logic

The November 7, 2026 [[stripe|Stripe]] guide describes coupons that calculate discounts for subscriptions and invoices using a Billing Script. Examples include annual-only discounts, capped percentages with metadata criteria and seat-based tiers. The Stripe-authored **Percentage off up to maximum** option is shown in the Dashboard's Create a Coupon flow. Custom script submission and deployment have a separate private-preview boundary (raw lines 7–31 and 161–163).

## Create and apply a script coupon

The API example posts to `/v1/coupons` with `script[id]` and `script[configuration]`. Its Stripe-authored example sets `max_discount_amount.amount=10000` and `max_discount_amount.currency=usd` for a USD 100 ceiling and `discount_percent=20` for 20%. The ceiling amount is in currency minor units, and the currency is a three-letter ISO code. The example uses `duration=forever`. Apply the result to subscriptions or invoices through the standard coupon process (raw lines 33–69).

The script coupon limitations exclude line-item coupons, Quote objects and Customer objects. Stacking one script coupon with another is unsupported. These limits have their own scope alongside the standard coupon rules (raw lines 71–78).

### April 2025 preview script coupon configuration

The April 30, 2025 preview introduced `script` on Coupon Create and the Coupon object. The release scoped the association to the Coupon object at that time. The Create request requires `script[id]` to identify the script and `script[configuration]` to supply its inputs. The REST table covers Create and the object. The PHP row separately lists `script` and `type` on the object. (April raw lines 9–15 and 30–54.)

The release’s `/v1/coupons` example uses `duration=once`, `discount_percent=20`, and a `max_discount_amount` of `10000` in `usd` for 20% off up to USD 100. The duration is an example value. The preview upgrade for direct REST requests used `Stripe-Version: 2025-04-30.preview`. (April raw lines 17–28 and 80–89.)

## Calculator inputs and validation

The captured interface receives `run_context`, coupon configuration and a `DiscountableItem`. The illustrative item has line items and gross amount, with optional customer, subscription and billing reason. Object inputs contain a subset of API fields. The function must return a `DiscountResult` on every invocation with both a numeric nonnegative `discount.amount.amount` and a string `discount.amount.currency` matching the invoice currency. Violations cause validation errors (raw lines 88–159 and 240–246).

The percentage example compares normalized configured and gross-amount currencies. If they match, it takes the lesser of the percentage calculation and the configured maximum. If they differ, the code returns zero in the gross-amount currency. This is sample behavior and guidance. The invoice-currency rule still applies to every result (raw lines 192–227 and 248–252).

## Private-preview script review

The guide describes authoring, testing and packaging with the public SDK. Merchants with private-preview access can submit packaged code to Stripe for review. After approval, Stripe imports it into a chosen sandbox. After the merchant verifies its behavior there, Stripe applies it in live mode. The capture establishes this review workflow and gives no evidence of account approval, deployment or a billed discount (raw lines 161–163 and 230–238).

## Related Pages

- [[stripe-subscriptions-coupons#Coupons]] — standard coupon lifecycle and duration.
- [[source-stripe-subscriptions-coupons#Other discount routes and scripts]] — discount alternatives.
- [[stripe-billing-scripts#Customer balance and discounts]] — script runtime and discount routes.

## Raw Sources

- [[raw/stripe-billing-subscriptions-script-coupons-2026-12-29|December 29, 2026 · Custom coupons]]

- [[raw/stripe-changelog-basil-2025-04-30-script-coupons-2026-11-07|April 30, 2025 script coupons preview changelog]]
- [[raw/stripe-billing-subscriptions-script-coupons-2026-11-07|Stripe guide captured November 7, 2026]]
