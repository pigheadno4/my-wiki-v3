---
title: "Stripe — Adds phone number collection to the Address Element in Checkout Sessions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-address-element]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/add-address-element-phone-collection-to-checkout"
raw_files:
  - "stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout-2026-12-29.md"
---

## December 29, 2026 · Adds phone number collection to the Address Element in Checkout Sessions

Stripe’s `2026-12-16.endive` release note documents phone number collection through either the Billing Address Element or the Shipping Address Element when using Elements with the Checkout Sessions API in `payment` or `subscription` mode. Only one Address Element can collect a phone number at a time, and customers must provide it when the field appears.

Set `phone_number_collection.enabled` to `true` when creating the Checkout Session, then set `fields.phone` to `always` on the chosen Address Element. To upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-12-16.endive` with direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout-2026-12-29|Adds phone number collection to the Address Element in Checkout Sessions, December 29]] · What’s new, line 9. Impact, line 13. Upgrade, REST API lines 17–26 and language-specific SDK instructions lines 28–103.

## Related

[[stripe]] · [[stripe-address-element]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout-2026-12-29|December 29, 2026 · Adds phone number collection to the Address Element in Checkout Sessions]]

