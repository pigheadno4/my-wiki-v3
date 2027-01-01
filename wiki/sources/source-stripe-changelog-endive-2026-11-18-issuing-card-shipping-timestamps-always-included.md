---
title: "Stripe — Shipping timestamps are always included on Issuing Card objects"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-issuing]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/issuing-card-shipping-timestamps-always-included"
raw_files:
  - "stripe-changelog-endive-2026-11-18-issuing-card-shipping-timestamps-always-included-2026-12-29.md"
---

## December 29, 2026 · Shipping timestamps are always included on Issuing Card objects

Stripe’s November 18, 2026 Endive release makes `shipping.shipped_at` and `shipping.delivered_at` required properties in Issuing Card responses. Both properties can still contain `null`.

- Handle `null` for `shipped_at` when Stripe has no recorded shipment time and for `delivered_at` when the shipment is undelivered or untracked or Stripe has no recorded delivery time.
- The optional-to-required change applies to REST, Ruby, Python, PHP and Node.js. Stripe lists Java, Go and .NET SDKs as unaffected by this field change.
- Check the current API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK upgrade instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-issuing-card-shipping-timestamps-always-included-2026-12-29|Shipping timestamps are always included on Issuing Card objects, December 29]] · What’s new and Impact, lines 7–13. Changes, lines 15–57. Upgrade, REST API and individual SDK instructions, lines 59–147.

## Related

[[stripe]] · [[stripe-issuing]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-issuing-card-shipping-timestamps-always-included-2026-12-29|December 29, 2026 · Shipping timestamps are always included on Issuing Card objects]]

