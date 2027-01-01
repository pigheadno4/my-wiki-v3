---
title: "Stripe — Build a subscriptions integration (embedded Checkout for web)"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=checkout&ui=embedded-page&platform=web"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6-2026-12-29.md"
---

## December 29, 2026 · Build a subscriptions integration (embedded Checkout for web)

Web developers can sell fixed-price subscriptions by mounting Stripe Checkout on their own site. After a payment attempt, retrieve the Checkout Session on the return page and remount Checkout for an `open` Session so the customer can retry.

- Create a Product and recurring Price for each plan. Set `mode=subscription`, `ui_mode=embedded_page` and a `return_url` containing `{CHECKOUT_SESSION_ID}`. Use the returned `client_secret` to mount Checkout.
- Load Stripe.js directly from `js.stripe.com` without bundling or self-hosting it. Avoid nesting Checkout in another iframe because some payment methods require redirects.
- Confirm whether the business collects sales tax, VAT or GST before omitting `automatic_tax[enabled]=true`. Without an active registration in the customer’s jurisdiction, Stripe calculates zero tax. Product `tax_code` is required for Managed Payments and optional otherwise.
- Monitor `customer.subscription.created`, `customer.subscription.updated` and `customer.subscription.deleted` even for customer-configured Accounts. Check subscription status and the subscribed Product for access. Store the Product ID, Subscription ID and status with the Account or Customer ID.

> [!warning] Contradiction
> The return-page instructions equate `complete` with payment success and the provisioning instructions equate `active` with payment. The direct debit tests show that a PaymentIntent can remain `processing` and later fail. For delayed methods, confirm payment success before granting paid access. Use `complete` to display the success page (lines 375–376, 496–502 and 514–520).

Evidence — [[raw/stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6-2026-12-29|Build a subscriptions integration (embedded Checkout for web), December 29]] · Lines 35–43, 63–85, 94–105, 197–228, 236–280, 298–354, 357–434, 436–504 and 508–526

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6-2026-12-29|December 29, 2026 · Build a subscriptions integration (embedded Checkout for web)]]

