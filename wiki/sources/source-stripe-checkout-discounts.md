---
title: "Stripe Checkout: Add Discounts"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/promotions"
raw_files:
  - "stripe-payments-checkout-promotions-2026-12-29.md"
  - "stripe-payments-checkout-promotions-2026-11-07.md"
  - "stripe-checkout-discounts-upsells-2025.md"
  - "stripe-checkout-discounts-2025.md"
  - "stripe-checkout-no-cost-orders-2025.md"
tags: [stripe, checkout, discounts, coupons, promotion-codes, coupon-api, no-cost-orders, free-orders]
---

## December 29, 2026 · Add discounts, upsells, and optional items

Stripe’s December 29, 2026 Checkout promotions directory invites merchants to request early access to private-preview pricing experiments. The experiment compares two prices for one product to see which earns more revenue in Checkout.

- Enter an email address to join the waitlist. The example sends a `POST` request to `https://docs.stripe.com/preview/register` with `email` and `preview` set to `pricing_experiments_preview` for the preview identifier. A request does not establish access.
- The directory also links to subtotal discounts using coupons and promotion codes, subscription trials and plan upgrades, optional complementary products, and no-cost orders. It specifically describes 100% discounts in payment mode.

On November 7, 2026, the directory ended with the no-cost orders link after five promotion topics (lines 5–17). On December 29, 2026, those entries remained unchanged (lines 5–17). The new section describes a two-price revenue comparison in private preview and shows how to request early access by email (lines 19–33). The addition establishes a documented waitlist, with no evidence of general availability or approval for any account.

Evidence — [[raw/stripe-payments-checkout-promotions-2026-12-29|Add discounts, upsells, and optional items, December 29]] · Lines 9–17 list the promotion guides. Run pricing experiments, lines 19–21, describes the comparison and preview status. Join the pricing experiments waitlist, lines 23–33, gives the email instruction and example request.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Guide for applying discounts in Stripe Checkout via coupons and promotion codes. Covers the Coupon API, applying coupons to sessions, creating customer-facing promotion codes with restrictions, and promotion code lifecycle.

## Key Takeaways

- **Max 1 discount per session**: `discounts` array supports only one coupon or promotion code
- **Two layers**: Coupon (server-side, fixed value) → Promotion Code (customer-facing, maps to coupon)
- **Apply coupon**: `discounts: [{ coupon: 'COUPON_ID' }]` on session create
- **Enable promo code input**: `allow_promotion_codes: true` on session create
- **Coupon params**: `percent_off` or `amount_off`, `currency`, `max_redemptions`, `redeem_by`, `applies_to` (product IDs)
- **Subscription discounts**: handled separately in Billing — see Billing docs for `duration` and subscription-specific behavior

## Coupon API

```js
stripe.coupons.create({
  percent_off: 20,   // or amount_off: 500
  duration: 'once',  // 'once' | 'repeating' | 'forever' (subscriptions only)
  max_redemptions: 50,
  redeem_by: 1735689600,  // Unix timestamp
  applies_to: { products: ['prod_...'] },  // limit to specific products
})
```

Multiple promotion codes can map to one coupon: `FALLPROMO` and `SPRINGPROMO` → same 25% coupon.

- [[source-stripe-subscriptions-coupons#March 2025 Basil coupon duration restriction and reversal]] — 2025-03-31.basil reference. Historical amount-off forever coupon restrictions and January 2026 Clover reversal.

- [[source-stripe-subscriptions-coupons#January 2026 Clover amount-off forever coupon restoration]] — 2026-01-28.clover reference. Dated restoration and distinct preexisting coupon and Checkout scopes.

## Promotion Code Restrictions

| Restriction | Param | Notes |
| --- | --- | --- |
| Specific customer | `customer` | Omit for any customer |
| First-time orders | `restrictions.first_time_transaction` | Guest customers count as first-time |
| Minimum amount | `restrictions.minimum_amount` + `minimum_amount_currency` | Checked at redemption; only initial payment for subscriptions |
| Expiration | `expires_at` | Can't exceed coupon's `redeem_by`; inherits coupon `redeem_by` if unset |
| Redemption limit | `max_redemptions` | Can't exceed coupon's `max_redemptions` |

- [[source-stripe-subscriptions-coupons#Create a promotion code API]] — Create a promotion code through the dated API, alongside the separate Checkout redemption rules.

## Code Uniqueness Rules

- Case-insensitive
- Customer-restricted codes: same `code` can be reused across different customers
- General-use codes: must be unique across all active general-use codes
- Inactivate with `active: false` → can reuse code for a new promotion code

## Promotion Code Lifecycle

- **Permanently inactive** when: underlying coupon becomes invalid, `max_redemptions` reached, or `expires_at` passed
- Cannot be reactivated once permanently inactive
- Deleting prevents future use but doesn't affect past redemptions

## No-Cost Orders

- **Requires**: API version 2023-08-16 or later
- **Path 1**: `unit_amount: 0` on price/`price_data` — Checkout skips payment method collection; guest customers not supported (auto-creates Customer)
- **Path 2**: 100% off coupon or promotion code (also works if coupon ≥ total)
- **Fulfillment**: handle `checkout.session.completed` — NOT PaymentIntent events; free sessions have no associated PaymentIntent
- **Payment Links + Pricing Tables**: default for accounts created after Aug 17, 2023; older accounts enable in Checkout Settings (3-day grace period — cannot disable after 3 days)
- **Testing sandbox**: use `+no_cost_orders` email suffix (e.g., `j.appleseed+no_cost_orders@example.com`)

- [[raw/stripe-changelog-2023-08-16-no-cost-orders-checkout-session-2026-11-07]] — August 2023 historical Checkout one-time no-cost order collection behavior.

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page
- [[stripe-subscriptions]] — Subscription discounts handled in Billing (see `duration` param)

## Raw Sources

- [[raw/stripe-payments-checkout-promotions-2026-12-29|December 29, 2026 · Add discounts, upsells, and optional items]]

- [[raw/stripe-payments-checkout-promotions-2026-11-07|Previous capture for comparison]]

- [[stripe-checkout-discounts-upsells-2025]] — Navigation index: discounts, free trials, upsells, optional items, no-cost orders
- [[stripe-checkout-discounts-2025]] — Coupon API, apply to session, promotion codes, all restriction params, uniqueness rules, lifecycle
- [[stripe-checkout-no-cost-orders-2025]] — No-cost orders: unit_amount=0 path, 100% coupon path, fulfillment via checkout.session.completed only, guest customer limitation, Payment Links/pricing tables opt-in, sandbox testing

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-checkout-discounts-2026-11-07|payments/checkout/discounts · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-no-cost-orders-2026-11-07|payments/checkout/no-cost-orders · 2026-11-07]] — No-cost orders and 100% discounts for one-time payments.
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)

- [[raw/stripe-payments-checkout-promotions-2026-11-07|payments/checkout/promotions · 2026-11-07]] — Promotions directory covering subscription trials and upsells, optional items and 100% discounts in payment mode.
