---
title: "Stripe — The Promotion Code object"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions-coupons]
canonical_url: "https://docs.stripe.com/api/promotion_codes/object"
raw_files:
  - "stripe-api-promotion-codes-object-2026-12-29.md"
  - "stripe-api-promotion-codes-object-2026-11-07.md"
---

## December 29, 2026 · The Promotion Code object

The December 29, 2026 Stripe Promotion Code object reference lists underscores as valid in customer-facing codes and explicitly includes sandbox objects in `livemode=false`. The object describes who can redeem a code, its underlying promotion and its redemption limits.

- `code` must be unique regardless of case across active promotion codes for each customer. An active code requires a valid coupon (lines 42–46).
- `customer` identifies the eligible customer and `customer_account` identifies the account representing that customer. Both fields are nullable (lines 51–55).
- `expires_at` marks when redemption ends. `max_redemptions` caps uses of this code, `times_redeemed` records actual uses and `restrictions` describes additional redemption conditions (lines 57–64, 72–76).

On November 7, 2026, the object reference listed letters A–Z and a–z, digits 0–9 and dashes. On December 29, 2026, it also lists underscores. Case-insensitive uniqueness across active codes for each customer remains unchanged (both captures, line 46). November described `livemode=false` for test mode. December specifies `false` for all non-live objects, explicitly including sandbox objects (both captures, line 61). The object edits do not establish a change to Create request validation or a service rollout date.

Evidence — [[raw/stripe-api-promotion-codes-object-2026-12-29|The Promotion Code object, December 29]] · Attributes, lines 42–76, especially `code` at lines 45–46 and `livemode` at lines 60–61. The example object is at lines 9–32.

## Related

[[stripe]] · [[stripe-subscriptions-coupons]]

## Raw Sources

- [[raw/stripe-api-promotion-codes-object-2026-12-29|December 29, 2026 · The Promotion Code object]]

- [[raw/stripe-api-promotion-codes-object-2026-11-07|Previous November 7 capture for comparison]]

