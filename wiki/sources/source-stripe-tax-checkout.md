---
title: "Stripe — Collect tax with Checkout"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout"
raw_files:
  - "stripe-tax-checkout-2026-12-29.md"
  - "stripe-tax-checkout-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Collect tax with Checkout

Stripe Tax automatically calculates taxes on purchases and subscriptions during a Checkout Session. For digital product sellers, the guide separately describes Managed Payments as transferring liability for sales tax, VAT and GST globally to Stripe.

Confirm that your Stripe Tax settings are complete. If you haven’t integrated Checkout, start with the Accept a Payment guide. For native mobile integrations, start with Build an in-app checkout with Checkout Sessions.

- Choose a hosted or embedded full page for a prebuilt interface, or Elements with the `Checkout Sessions API` for control over payment form layout.
- Choose Mobile Checkout Elements to calculate and display tax in iOS, Android or React Native apps. The tax ID guide covers collecting VAT and other customer tax IDs.

November 7, 2026 listed a Stripe-hosted page or embedded form, Checkout elements and tax ID collection (L19–21). December 29, 2026 adds a native mobile starting guide and Mobile Checkout Elements, describes both prebuilt options as full pages and explicitly pairs Elements with the `Checkout Sessions API` (L13, L21–24). Both captures retain the calculation scope, Managed Payments liability distinction, Checkout quickstart, settings check and tax ID guidance (November L9–13, L21, December L9–15, L24).

Evidence — [[raw/stripe-tax-checkout-2026-12-29|Collect tax with Checkout, December 29]] · December 29, 2026 L9–15 and Choose your integration L17–24

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described automatic tax calculation for purchases and subscriptions during a Checkout Session. It separately described the transfer of tax liability to Stripe through Managed Payments for digital products.

## Key takeaways and detail locators

- For digital product sellers, the guide said Managed Payments made Stripe responsible for handling sales tax, VAT, and GST globally. The Checkout calculation description did not itself establish a transfer of liability (L9–11).
- The guide directed all readers to confirm that their Stripe Tax settings were complete before starting. Readers who had not yet integrated Checkout were directed to the [Accept a Payment guide](https://docs.stripe.com/checkout/quickstart.md) first (L11–13).
- The integration choices were [Checkout page](https://docs.stripe.com/tax/checkout/page.md) for a prebuilt hosted page or embedded form, [Checkout elements](https://docs.stripe.com/tax/checkout/elements.md) for control over payment form layout, and [Collect tax IDs with Checkout](https://docs.stripe.com/tax/checkout/tax-ids.md) for VAT and other customer tax IDs. The table provided descriptions and links only (L15–21).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-checkout-2026-12-29|December 29, 2026 · Collect tax with Checkout]]

- [[raw/stripe-tax-checkout-2026-11-07|tax/checkout · 2026-11-07]]
