---
title: "Stripe — Adds custom coupon support to preview SDKs"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions-coupons]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/adds-custom-coupon-support-to-preview-sdks"
raw_files:
  - "stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks-2026-12-29.md"
---

## December 29, 2026 · Adds custom coupon support to preview SDKs

Stripe’s November 18, 2026 public-preview release exposes `custom` and `type` directly in preview SDKs for creating coupons that use extensions to calculate discounts at billing time. The `2026-11-18.preview` change leaves the GA API unaffected.

- Create a Coupon with `type: "custom"` and a `custom` object containing an extension reference and optional configuration. The response’s `custom` property includes the extension ID, version and configuration.
- Check the current API version in Workbench. Upgrade to the corresponding preview SDK or, without an SDK, send `Stripe-Version: 2026-11-18.preview` on API requests.
- Upgrade webhook endpoint API versions and test the integration, including Connect if used. The language-specific instructions then direct developers to perform the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks-2026-12-29|Adds custom coupon support to preview SDKs, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–93. Upgrade, REST API lines 97–106 and language-specific SDK versions and rollback instructions lines 108–183.

## Related

[[stripe]] · [[stripe-subscriptions-coupons]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks-2026-12-29|December 29, 2026 · Adds custom coupon support to preview SDKs]]

