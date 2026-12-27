---
title: "Stripe — Connect platforms using the Sources API (deprecated)"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/connect"
raw_files:
  - "stripe-sources-connect-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented how Connect platforms used the deprecated Sources API for destination and direct charges, including payment attribution and card Source cloning. Stripe planned to remove support without specifying a date, required existing integrations to migrate to Payment Intents and Payment Methods, and excluded new integrations from using Sources.

## Key takeaways and detail locators

- The migration guide and Payment Methods API reference superseded this page. Stripe directed new integrations to its payment method integration options (L9–18).
- For destination charges, Stripe recommended creating Sources on the platform and specifying the destination when creating Charges. The platform charged the customer and transferred the necessary amount to the destination account. The platform name appeared on statement descriptors for both cards and alternative payment methods. Card charges were attributed to the connected account and alternative payment method charges to the platform (L22–26).
- Direct charges required the connected account to be onboarded for the payment method and the Source to exist on that account. For server-side creation, supported libraries could authenticate with the `Stripe-Account` header (L28–30, L54).

> [!warning] Contradiction
> The Stripe.js prose specified `source.stripeAccount`, but the iDEAL example passed `stripeAccount` when initializing Stripe.js and omitted it from the `createSource` arguments (L30–52).

- For direct charges, a platform could create a card Source, attach it to a Customer and clone it to a connected account. The example supplied `customer`, `original_source` and `usage` in the request body and the connected account ID in the `Stripe-Account` header (L56–71).
- Card Sources were generally reusable. The platform could restrict a clone to `single_use` by setting `usage` during cloning. Stripe instructed platforms to attach reusable card Sources on connected accounts to Customers before charging them (L73–75).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-connect-2026-11-07|sources/connect · 2026-11-07]]
