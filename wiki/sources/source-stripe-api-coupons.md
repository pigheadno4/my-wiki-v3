---
title: "Stripe — Coupons"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions-coupons]
canonical_url: "https://docs.stripe.com/api/coupons"
raw_files:
  - "stripe-api-coupons-2026-12-29.md"
  - "stripe-api-coupons-2026-11-07.md"
---

## December 29, 2026 · Coupons

You can apply a coupon to a supported billing object and independently restrict eligible product line items with `applies_to.products`. Coupons exclude conventional one-off charges and PaymentIntents.

Fixed coupons take a percentage or amount off. Custom coupons use scripts to calculate discounts dynamically for subscriptions and invoices. The general application list includes customers’ subscriptions, invoices, Checkout Sessions, quotes and other supported billing objects. The overview lists create, update, retrieve, list and delete endpoints and the `coupon.created`, `coupon.deleted` and `coupon.updated` events.

On November 7, 2026, line 40 described percentage or amount discounts and listed subscriptions, invoices, Checkout Sessions and quotes. On December 29, 2026, line 40 distinguishes fixed discounts from custom script calculations for subscriptions and invoices and explicitly separates optional product eligibility from the billing object receiving the coupon. Both captures exclude conventional one-off charges and PaymentIntents. The endpoint and event lists are unchanged (both dates, lines 7–38). The expanded description does not establish a rollout or a change to request validation.

Evidence — [[raw/stripe-api-coupons-2026-12-29|Coupons, December 29]] · Endpoints, lines 7–27. Events, lines 29–38. Coupon types, application scope, product eligibility and exclusions, line 40.

## Related

[[stripe]] · [[stripe-subscriptions-coupons]]

## Raw Sources

- [[raw/stripe-api-coupons-2026-12-29|December 29, 2026 · Coupons]]

- [[raw/stripe-api-coupons-2026-11-07|Previous November 7 capture for comparison]]

