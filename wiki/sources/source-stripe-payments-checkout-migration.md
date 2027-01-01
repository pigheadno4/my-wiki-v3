---
title: "Stripe — Checkout migration guide"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/migration"
raw_files:
  - "stripe-payments-checkout-migration-2026-12-29.md"
  - "stripe-payments-checkout-migration-2026-11-07.md"
tags: [stripe, checkout]
---

## December 29, 2026 · Checkout migration guide

Stripe’s guide maps six business models from legacy Checkout’s card-entry modal and client-side tokens or sources to hosted Checkout Sessions or Payment Links. It points developers who want full control over checkout to Elements and the Payment Intents API.

- Stripe advises SDK users to upgrade to the latest version. For dynamic purchases or subscriptions, create a Session on the server in `payment` or `subscription` mode, redirect the customer to the returned URL and configure `success_url` for their return. The Connect example shows a direct charge using the connected account’s `Stripe-Account` header and `payment_intent_data[application_fee_amount]` (L12–44, L87–123, L165–200, L202–206, L265–278).
- For services charged later, use `setup` mode to collect payment details without an immediate charge. Retrieve the Session’s SetupIntent when ready to prepare the payment. For fixed-price products and simple subscriptions, the guide recommends a Dashboard Payment Link and buy button using a Product and Price (L280–284, L343–353, L394–424, L465–496).
- Hosted Checkout replaces the legacy JavaScript payment callback with a redirect through `success_url`. The guide maps `amount` to the sum of line items. `allowRememberMe` is unsupported. Stripe suggests `customer_account` or `customer` to reuse existing customers, or Link to save and reuse payment information (L498–505, L517).

On November 7, 2026, Stripe linked to a general integration comparison when hosted Checkout or Payment Links did not fit (L10). On December 29, 2026, it instead points developers seeking full checkout control to Elements and the Payment Intents API (L10). The future-payment setup link moved from `payments/save-and-reuse.md?platform=checkout` to `payments/checkout/save-and-reuse.md` (both captures L282). The setup and SetupIntent retrieval instructions remain the same (both L343–353). Changes to token, Price and connected-account placeholders affect example spelling only (both L78, L157, L161, L237, L268, L311, L385, L457, L461).

Evidence — [[raw/stripe-payments-checkout-migration-2026-12-29|Checkout migration guide, December 29]] · December 29, 2026, L10–44 for integration choice and SDK guidance, L265–278 for Connect direct charges, L343–353 for future payments and L498–518 for parameter conversion.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-checkout-migration-2026-12-29|December 29, 2026 · Checkout migration guide]]

- [[raw/stripe-payments-checkout-migration-2026-11-07|payments/checkout/migration · 2026-11-07]]
