---
title: "Stripe — Collect tax with Checkout"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout"
raw_files:
  - "stripe-tax-checkout-2026-11-07.md"
tags: [stripe, tax]
---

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

- [[raw/stripe-tax-checkout-2026-11-07|tax/checkout · 2026-11-07]]
