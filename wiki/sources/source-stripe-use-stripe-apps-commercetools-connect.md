---
title: "Stripe — Apps for Commercetools Connect"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/commercetools-connect"
raw_files:
  - "stripe-use-stripe-apps-commercetools-connect-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described two apps built on Commercetools Connect for integrating Stripe Payments with prebuilt or custom checkout. Both integration paths were SAQ-A eligible for PCI compliance (L7–L9).

## Key takeaways and detail locators

- For Commercetools prebuilt checkout, Stripe Payment for Checkout provided access to native Payment Element support (L23–L25).
- For custom checkout, the Composable Commerce app translated webhook events between Stripe and Commercetools and supported the Payment Element and Express Checkout (L30–L32).
- The guide documented flat-rate and tiered subscriptions for Composable Commerce. Merchants could configure recurring products in the Commercetools merchant center and use Stripe billing and invoicing (L21).
- Both apps supported automatic and manual capture and refunds. They mapped the Payment Intent API and payment events to the Commercetools payment schema. Automation triggered after order creation updated payment and order statuses in Commercetools (L13–L17).
- Customers could select saved payment methods in the Payment Element through Customer Sessions (L15).
- Both apps used deferred intents and server-side PaymentIntent confirmation. Automatic support applied to payment methods compatible with both dynamic payment methods and deferred PaymentIntents (L19).
- Separate installation and configuration guides were linked for Commercetools Checkout and the Stripe Payment Composable app (L39–L40).

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-commercetools-connect-2026-11-07|use-stripe-apps/commercetools-connect · 2026-11-07]]
