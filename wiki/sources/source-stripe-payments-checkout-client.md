---
title: "Stripe — Deprecated client-only Checkout for one-time payments"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/client"
raw_files:
  - "stripe-payments-checkout-client-2026-12-29.md"
  - "stripe-payments-checkout-client-2026-11-07.md"
tags: [stripe, checkout]
---

## December 29, 2026 · Deprecated One-time payments with Checkout

Stripe’s deprecated client-only Checkout guide describes accepting one-time card payments from a website without server-side Checkout code. The December 2026 revision updates local webhook testing and leaves completion handling to the developer.

- The historical flow required enabling client-only Checkout in the Dashboard, creating a Product and one-time Price, and matching Dashboard domains to the success and cancel URLs before going live. Stripe directs readers to client-and-server Checkout and recommends Payment Links for a no-code workflow (lines 9–16, 20–43, 79–85).
- A success redirect alone cannot establish payment. Anyone can visit the URL, and paying customers may close the tab before returning. The Ruby example verifies signatures and acknowledges valid events but leaves `checkout.session.completed` handling unimplemented. It shows no payment-status check or fulfillment operation (lines 174–187, 224–255).
- The guide instructs merchants to validate client-supplied shipping countries during fulfillment and points to client-and-server Checkout for stricter upfront validation or reuse of existing Customer objects (lines 323–327, 386).

> [!warning] Contradiction
> The Stripe Checkout topic records the Clover removal of `stripe.redirectToCheckout`, while this deprecated guide still calls it. The guide also describes `shipping` and a new Customer on successful Session completion even for a returning email, whereas the topic describes `shipping_details` and guest customers. Keep the guide’s claims specific to the historical client-only integration (lines 103–113, 325, 386).

On November 7, 2026, the local forwarding example used `stripe listen --forward-to localhost:4242/webhook` without a stated CLI minimum, and the Ruby completion branch extracted `event.data.object` (lines 194–199, 243–253). On December 29, 2026, the forwarding example requires Stripe CLI v1.51.0 or later and adds `--all-snapshot`. The Ruby branch replaces Session extraction with a TODO to define and call a handler (lines 194–201, 245–254). Neither example implements fulfillment. The deprecation and replacement guidance remains unchanged (both captures, lines 9–16).

Evidence — [[raw/stripe-payments-checkout-client-2026-12-29|Deprecated One-time payments with Checkout, December 29]] · Confirm the payment is successful → Webhooks, lines 192–255, especially 196–201 and 245–254. See lines 9–16 for replacement routes and 174–177 for redirect risks.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-checkout-client-2026-12-29|December 29, 2026 · Deprecated One-time payments with Checkout]]

- [[raw/stripe-payments-checkout-client-2026-11-07|payments/checkout/client · 2026-11-07]]
