---
title: "Stripe — Adds support for requesting Scalapay Payment Links"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-links]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/scalapay-payment-method-support-payment-links"
raw_files:
  - "stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links-2026-12-29.md"
---

## December 29, 2026 · Adds support for requesting Scalapay Payment Links

Stripe’s `2026-10-28.endive` release lets developers explicitly request `scalapay` in `payment_method_types` when creating or updating a Payment Link. The Payment Link object can also return `scalapay` in that property.

Stripe previously offered Scalapay through dynamic payment methods when developers omitted `payment_method_types`. Existing integrations require no changes. To adopt the release, use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` with direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links-2026-12-29|Adds support for requesting Scalapay Payment Links, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–61, lists REST and SDK differences. Upgrade, lines 63–151, covers version selection and testing.

## Related

[[stripe]] · [[stripe-payment-links]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links-2026-12-29|December 29, 2026 · Adds support for requesting Scalapay Payment Links]]

