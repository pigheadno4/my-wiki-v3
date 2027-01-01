---
title: "Stripe Subscription Coupons and Promotion Codes"
type: concept
category: technology
tags: [stripe, subscriptions, coupons, promotion-codes, discounts, stackable]
---

## Overview

Fixed discounts take a percentage or an amount off. The [[source-stripe-api-coupons#December 29, 2026 · Coupons|December 29 reference]] also describes custom coupons that use scripts to calculate subscription and invoice discounts dynamically. See [[source-stripe-billing-subscriptions-script-coupons]] for scope and preview limits. Customer-facing promotion codes map to coupons. The 2026-11-07 guide states up to 20 coupon- or code-derived discounts on a subscription, subscription item, **or invoice**; it does not establish one combined budget across those objects. See [[source-stripe-subscriptions-coupons]].

## Coupons

```js
stripe.coupons.create({ duration: 'once'|'forever'|'repeating', percent_off|amount_off, ... })
```

- The subscription guide describes `name` as the editable field. The 2026-11-07 [Update Coupon API reference](https://docs.stripe.com/api/coupons/update) also lists `metadata` and amount-based `currency_options`; its prose calls base `currency`, `duration`, and `amount_off` immutable. See [[source-stripe-subscriptions-coupons#Update a coupon API]].
- Use `applies_to` to restrict a coupon to up to 100 products. A subscription with no matching product gets no discount from the coupon. See [[source-stripe-subscriptions-coupons#December 29, 2026 · Coupons and promotion codes|December 29 guide]].
- `max_redemptions`: coupon limit across all customers; direct coupon applications and promotion-code redemptions both consume that coupon's counter. `redeem_by`: expiration. See [[source-stripe-subscriptions-coupons]] (2026-11-07 lines 209–215).
- Deleting prevents future use but doesn't remove existing discounts

**Duration behaviors**:
- `once` — applies to first invoice; **removed from `subscription.discounts` after invoice finalizes** (sub may appear to have no discount)
- `repeating` — `duration_in_months` months
- `forever` — all invoices indefinitely
- Backdating: duration counts from backdate start date, not API call time

- [[source-stripe-subscriptions-coupons#Create a coupon API]] — 2026-11-07 Create API reference for amount and currency inputs, duration, and redemption deadline.

- [[source-stripe-billing-subscriptions-script-coupons]] — Script coupons calculate subscription or invoice discounts. The guide limits script-on-script stacking and excludes line-item coupons, Quotes and Customers. The Stripe-authored capped percentage is a separate workflow from custom-code deployment in private preview.

- [[source-stripe-billing-subscriptions-service-period-coupons]] — Billing subscriptions service period coupons.

- [[source-stripe-subscriptions-coupons#January 2026 Clover amount-off forever coupon restoration|January 2026 Clover amount-off forever coupon restoration]] — January 2026 restoration of amount-off `forever` coupons across API versions, with the specific application surfaces listed in the changelog.

## Promotion Codes

- [[source-stripe-api-promotion-codes-object#December 29, 2026 · The Promotion Code object|The Promotion Code object]] — December 29, 2026 Stripe Promotion Code object reference for valid code characters, customer eligibility, redemption limits and sandbox `livemode` values.

Customer-facing codes (`FALLPROMO` → 25% off coupon). Multiple codes per coupon.

- Case-insensitive. Distinct customer-restricted active codes may reuse a string; an active code redeemable by any customer cannot share that string with another active code. An inactivated string can be reused. See [[source-stripe-subscriptions-coupons]] (2026-05-13 lines 265–281; 2026-11-07 lines 245–261).
- Restrictions: `first_time_transaction`, `minimum_amount` (checked at redemption — first payment only), `expires_at`, `max_redemptions`, specific `customer`
- Deactivate via `active: false`; permanently inactive once expired or max reached
- The [[source-stripe-subscriptions-coupons#Update a promotion code API|2026-11-07 Promotion Code Update reference]] requires a still-valid Coupon and an otherwise redeemable Promotion Code for reactivation.
- **Cannot apply with amount restrictions** to: Subscription Items, Invoice Items, subscription updates, future schedule phases

- [[source-stripe-subscriptions-coupons#September 2025 Clover promotion code coupon migration|September 2025 Clover promotion code coupon migration]] — The September 30, 2025 Clover release moves Promotion Code coupon references into `promotion.coupon` on Create and the object, with no automatic expansion on retrieval.

## Stackable Discounts

Apply discounts at subscription and subscription-item levels. The 2026-11-07 guide also states a limit of up to 20 on an invoice; coupon- and promotion-code-derived discounts share each stated target limit. The 2026-05-13 stacking section says up to 20 entries per `discounts` parameter. See [[source-stripe-subscriptions-coupons]].

- Order matters: `percent_off` before `amount_off` = different total than reverse
- Must include all desired discounts when updating (pass old + new)
- Set `discounts = ""` to clear the subscription’s discounts. A customer-level discount, if present, then applies to invoices. See [[source-stripe-subscriptions-coupons#December 29, 2026 · Coupons and promotion codes|December 29 guide]].
- Updating discounts alone creates neither prorations nor an invoice. A separate billable current-cycle change, such as a quantity or price change, can trigger proration; if combined in the same call, the proration uses the updated discount state. See [[source-stripe-subscriptions-coupons]] (2026-05-13 lines 583–587; 2026-11-07 lines 499–503).

The separate November **private-preview** [[source-stripe-billing-subscriptions-service-period-coupons]] follows the service dates that overlap the configured discount window. Adding it during an overlapping period can create prorations. `current_period_start` can create adjustments while leaving prior consumed service undiscounted. Amount-off allowance is per iteration, and credit prorations can restore it. Apply ordinary discount-only rules within their standard coupon scope.

- [[source-stripe-subscriptions-coupons#Delete a Customer's applied discount]] — 2026-11-07 REST reference for Customer-level discount removal and the no-discount error.
- [[source-stripe-api-discounts-object]] — 2026-11-07 Discount object reference for array expansion and the distinct Checkout, invoice, and subscription fields.

- [[source-stripe-billing-subscriptions-script-coupons]] — Separate script Coupon stacking restriction in the November capture.

- [[source-stripe-subscriptions-coupons#March 2025 Basil stackable discount migration|March 2025 Basil stackable discount migration]] — March Basil REST replacement directions and the individual request and response fields removed.

- [[source-stripe-api-discounts-object#September 2025 Clover Discount source migration|September 2025 Clover Discount source migration]] — The September 30, 2025 Clover change replaces top-level auto-expanded `Discount.coupon` with a typed `source`, affecting response and event readers.

## Apply via Checkout

```js
stripe.checkout.sessions.create({ allow_promotion_codes: true }) // shows promo code box
// OR:
stripe.checkout.sessions.create({ discounts: [{ coupon: 'id' }] }) // pre-applied
```

## Alternative Discount Methods

Negative customer balance, negative invoice items, cheaper price object.

- [[source-stripe-billing-scripts-discount-calculation]] — Billing scripts discount calculation.

- [[source-stripe-billing-subscriptions-script-coupons]] — Billing subscriptions script coupons.

## Sources

- [[source-stripe-subscriptions-coupons]] — full guide: coupon creation, promotion code restrictions, stackable discounts, alternative methods

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks#December 29, 2026 · Adds custom coupon support to preview SDKs|Adds custom coupon support to preview SDKs]] — Stripe `2026-11-18.preview` changelog for creating extension-backed Coupons directly in preview SDKs and upgrading integrations.

- [[source-stripe-api-coupons#December 29, 2026 · Coupons|Coupons]] — Stripe Coupons v1 API overview covering discount types, billing objects, product eligibility and one-off payment exclusions.
- [[source-stripe-subscriptions-coupons#December 29, 2026 · Create a coupon|Create a coupon]] — Stripe Create a coupon REST reference for `POST /v1/coupons`, including the `type=custom` requirement when supplying `custom`.
- [[source-stripe-subscriptions-coupons#December 29, 2026 · Create a promotion code|Create a promotion code]] — December 29, 2026 Stripe REST reference for `POST /v1/promotion_codes`, including underscores in customer-facing codes and the coupon’s `redeem_by` deadline.

- [[source-stripe-subscriptions-coupons#December 29, 2026 · Coupons and promotion codes|Coupons and promotion codes]] — Stripe subscription guide for restricting a coupon to up to 100 products and applying the same eligibility list to associated promotion codes.

- [[source-stripe-billing-subscriptions-script-coupons#December 29, 2026 · Custom coupons|Custom coupons]] — Stripe Billing guide to script coupons for subscriptions and invoices, including capped percentages and private-preview review of custom scripts.

- [[source-stripe-billing-subscriptions-service-period-coupons#December 29, 2026 · Service period coupons|Service period coupons]] — Stripe private-preview guide to subscription service period coupons, their schedules and the Checkout Sessions exclusion.
