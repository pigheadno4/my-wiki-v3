---
title: "Stripe — Checkout migration guide"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/migration"
raw_files:
  - "stripe-payments-checkout-migration-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 guide maps six business models from legacy Checkout’s card-entry modal and client-side tokens or sources to Stripe-hosted Checkout Sessions or Payment Links. It covers server-created Sessions, hosted redirects, saving payment methods for later use and conversion of legacy configuration options.

## Key takeaways and detail locators

- The guide advises SDK users to upgrade to the latest version. It specifies neither an SDK version nor a legacy shutdown date. The business model selector identifies the six migration paths (L10–44).
- For dynamic products and pricing, the website calls a server endpoint that creates a `payment` Session with line items. For dynamic subscriptions, the server creates a `subscription` Session with a Price. The example includes a 30-day trial. Both flows redirect the customer to the returned Session URL and use `success_url` for the return to the website. The guide links separately to fulfillment guidance (L46–50, L87–123, L125–129, L165–200).
- For Connect platforms, the direct-charge example creates a payment Session with the connected account’s `Stripe-Account` header and `payment_intent_data[application_fee_amount]`. Destination charges and separate charges and transfers appear only as links to `?platform=web&ui=stripe-hosted` guides (L202–206, L240–278).
- For services charged later, the `setup` example collects payment details without an immediate charge. It uses `currency=usd` and includes `{CHECKOUT_SESSION_ID}` in `success_url`. When ready to collect payment, the merchant retrieves the SetupIntent from the Session to prepare the transaction. The linked setup and retrieval guides use `?platform=checkout` and `?payment-ui=stripe-hosted#retrieve-checkout-session`, respectively (L280–284, L320–353).
- For fixed-price products and simple subscriptions, the guide recommends creating a Product and Price, creating a Payment Link in the Dashboard and generating a buy button for the website. The subscription example uses a monthly recurring Price (L355–357, L394–424, L426–428, L465–496).
- The conversion table maps legacy `amount` to the sum of line items and replaces the token or source callback with a hosted return through `success_url`. `allowRememberMe` is unsupported. The guide suggests `customer_account` or `customer` for existing customers, or Link for saving and reusing payment information. The table also covers billing and shipping addresses, postal codes, branding, product details, email, locale and button labels (L498–520).

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-migration-2026-11-07|payments/checkout/migration · 2026-11-07]]
