---
title: "Stripe — Adds support for car rental and lodging industry metadata"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-industry-metadata]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/car-rental-and-lodging-industry-metadata"
raw_files:
  - "stripe-changelog-endive-2026-11-18-car-rental-and-lodging-industry-metadata-2026-12-29.md"
---

## December 29, 2026 · Adds support for car rental and lodging industry metadata

Stripe’s `2026-11-18.endive` release adds `payment_details.car_rental_data` and `payment_details.lodging_data` when you create, update, confirm or capture a `PaymentIntent`. Supported payment methods include cards and Klarna.

- If your preview integration uses `taxes`, migrate to `car_rental_data.total.tax.tax_items` or `lodging_data.total.tax.tax_items` under `payment_details` before upgrading. API version `2026-11-18.endive` and later reject `taxes` for this metadata.
- Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Update webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-car-rental-and-lodging-industry-metadata-2026-12-29|Adds support for car rental and lodging industry metadata, December 29]] · What’s new and Impact, lines 9–15. Changes, lines 17–65, lists REST and SDK fields. Upgrade, lines 67–155, gives request versioning, SDK versions and testing steps.

## Related

[[stripe]] · [[stripe-industry-metadata]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-car-rental-and-lodging-industry-metadata-2026-12-29|December 29, 2026 · Adds support for car rental and lodging industry metadata]]

