---
title: "Stripe — Deprecated client-only Checkout for one-time payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/client"
raw_files:
  - "stripe-payments-checkout-client-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 capture documents a deprecated client-only Checkout integration for one-time card payments. Merchants configured products and prices and initiated hosted Checkout from the browser without server-side checkout code. Stripe says this integration is no longer actively maintained and points readers to client-and-server Checkout or Payment Links for a no-code workflow.

## Key takeaways and detail locators

- The guide describes enabling client-only Checkout in the Dashboard and creating a Product and one-time Price through the Dashboard or API. Each sandbox product copy creates a separate live product, and later sandbox changes do not propagate to existing copies (lines 20–65).
- The historical HTML and React examples load Stripe.js with a publishable key and call `stripe.redirectToCheckout` with Price IDs, quantities, `mode: 'payment'` and `successUrl`. The guide describes a cancel URL for customers who click the logo before paying and requires matching Dashboard domains before going live. Both examples omit `cancelUrl` (lines 79–85, 89–172).
- Anyone can visit the success URL directly, and a paying customer can close the tab before returning. The guide describes manual fulfillment from successful Dashboard payments, custom webhooks and third-party automation (lines 174–194, 256–262).
- With a webhook endpoint, the guide describes redirecting after acknowledgement or 10 seconds after successful payment if the endpoint is down or acknowledgement fails. The Ruby example verifies the signature, extracts the Session on `checkout.session.completed` and returns HTTP 200. It shows no payment-status check or fulfillment operation (lines 201–254).
- Wallet display required Dashboard enablement and a valid card registered with the relevant wallet. The guide lists Safari on macOS 10.14.1+ or iOS 12.1+ for Apple Pay and Chrome or Safari for Google Pay. These conditions belong to this deprecated integration (lines 276–299).
- Shipping collection required `shippingAddressCollection.allowedCountries` with two-letter ISO country codes. Because the browser supplied the list, merchants needed to validate the destination during fulfillment. The guide points to client-and-server Checkout for stricter upfront validation and describes the completed Session’s `shipping` property and completion webhook payload (lines 320–343).
- `customerEmail` prefilled the email address. The guide says successful Session completion created a new Customer even when the email matched a returning customer. It suggests client-and-server Checkout for reusing Customer objects (lines 366–385).

> [!warning] Contradiction
> The deprecated examples still call `stripe.redirectToCheckout`, which the Checkout concept records as removed in the September 2025 Clover change. The guide’s `shipping` field and automatic creation of a new Customer also differ from the concept’s `shipping_details` and guest-customer descriptions. Preserve these as historical client-only behavior. The guide identifies `/payments/accept-a-payment?integration=checkout` and `/payment-links` as replacement routes (lines 9–16).

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-client-2026-11-07|payments/checkout/client · 2026-11-07]]
