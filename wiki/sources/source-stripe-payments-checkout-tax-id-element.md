---
title: "Stripe — Collect tax IDs with the Tax ID Element"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax-id-element]
canonical_url: "https://docs.stripe.com/payments/checkout/tax-id-element"
raw_files:
  - "stripe-payments-checkout-tax-id-element-2026-12-29.md"
---

## December 29, 2026 · Collect tax IDs with the Tax ID Element

The December 29, 2026 guide explains how to collect customers’ business tax IDs in a Stripe Elements integration using the Checkout Sessions API. It covers mandatory server configuration, business name collection and optional real-time verification.

- Create the Checkout Session with `ui_mode` set to `elements` and `tax_id_collection.enabled` set to `true`, even when the Element always displays. Return the Session’s `client_secret` as `clientSecret` for the client to initialize Checkout and create and mount the Tax ID Element.
- When `name_collection.business.enabled` is `true` and the Element is mounted, the SDK forces the Element and business name row to display unless either `visibility` or `fields.businessName` is explicitly `never`. It forces business name validation to `always` only when `name_collection.business.optional` is `false` and preserves the configured validation when it is `true`. In countries without a supported tax ID type, only the business name field appears under these overrides.
- When the Element collects the business name, unmount it before calling `updateBusinessName()` to avoid an error at `confirm()`. If either display option is explicitly `never`, the SDK skips the overrides and you must collect the name through your own input with `updateBusinessName()`.
- Real-time verification requires a Tax Complete subscription or Tax Custom pricing. The example sets `verification.taxId.mode` to `if_supported`. Stripe checks Australian ABNs, EU VAT numbers and GB VAT numbers against government databases as customers type. If a database is unavailable, Stripe checks the format synchronously and completes verification asynchronously. The `change` event exposes `verification.taxId.status`, and the Element’s `complete` status reflects the result.

Evidence — [[raw/stripe-payments-checkout-tax-id-element-2026-12-29|Collect tax IDs with the Tax ID Element, December 29]] · December 29, 2026, lines 7–26 for Checkout Sessions scope and server enablement, 28–66 for client initialization and mounting, 68–80 for business name overrides and confirmation errors, and 82–101 for verification eligibility, supported IDs, fallback and event status.

## Related

[[stripe]] · [[stripe-tax-id-element]]

## Raw Sources

- [[raw/stripe-payments-checkout-tax-id-element-2026-12-29|December 29, 2026 · Collect tax IDs with the Tax ID Element]]

