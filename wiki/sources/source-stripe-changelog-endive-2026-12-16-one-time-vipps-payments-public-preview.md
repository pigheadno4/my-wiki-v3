---
title: "Stripe — Adds one-time Vipps payments"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/one-time-vipps-payments-public-preview"
raw_files:
  - "stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview-2026-12-29.md"
---

## December 29, 2026 · Adds one-time Vipps payments

Stripe’s December 16, 2026 release note documents public preview support for eligible businesses to accept one-time Vipps payments through Payment Intents, Checkout Sessions and Payment Links on `2026-12-16.preview`. Recurring Vipps payments remained in private preview.

- Eligible business locations include Australia, Canada, every EEA country except Iceland, Hong Kong, Japan, Singapore, Switzerland, the United Kingdom and the United States. Supported currencies include `dkk`, `eur`, `gbp`, `nok`, `sek` and `usd`. All Connect charge types support Vipps.
- Set `type` to `vipps` when creating a `PaymentMethod`. Vipps supports automatic and manual capture. Stripe documents Adaptive Pricing for automatic capture. With dynamic payment methods, set `payment_method_options.vipps.capture_method` to `manual` when creating or updating a `PaymentIntent` to force manual capture for Vipps. Existing line items populate the Vipps receipt when amount details are available.
- One-time payments on `2026-12-16.preview` require no special preview header. Integrations already using `vipps_preview=v1` can keep it. Contact your Stripe account team about recurring access.
- Check the API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview-2026-12-29|Adds one-time Vipps payments, December 29]] · What’s new, lines 9–17. Impact, lines 21–25. Changes, lines 27–99, lists REST API and SDK additions. Upgrade, lines 101–189, gives REST instructions and language-specific SDK versions and rollback steps.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview-2026-12-29|December 29, 2026 · Adds one-time Vipps payments]]

