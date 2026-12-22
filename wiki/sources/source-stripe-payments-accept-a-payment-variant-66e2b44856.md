---
title: "Stripe — Accept a Payment with a Full Embedded Checkout Page"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/accept-a-payment?payment-ui=checkout&ui=embedded-page"
raw_files:
  - "stripe-payments-accept-a-payment-variant-66e2b44856-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 web guide documents how to create an `embedded_page` Checkout Session on the server and mount Stripe’s prebuilt payment form with Stripe.js or React. It covers return-page messaging and retries, webhook-driven fulfillment, delayed payment tests, wallet display restrictions, and the distinction between saving payment methods for later charges and obtaining consent for future card prefill.

## Key takeaways and detail locators

- **Full embedded page** — The integration walkthrough starts with Stripe account registration. The prebuilt form has limited customization through Dashboard branding settings. The introductory `ui_mode=elements` instructions describe a separate Payment Element integration.
- **Create a Checkout Session [Server-side]** — Create a Session with `ui_mode=embedded_page` and configure line items. For a custom return page that retrieves Session status, include `{CHECKOUT_SESSION_ID}` in `return_url`. Checkout substitutes the Session ID before redirecting. Return the Session’s `client_secret` to the client for mounting. Stripe recommends an `integration_identifier` for tracking.
- **Mount Checkout [Client-side]** — Initialize Stripe.js with a publishable key and supply an asynchronous `fetchClientSecret` callback that requests a Session from the server. The HTML example loads Endive Stripe.js, calls `stripe.createEmbeddedCheckoutPage`, and mounts the result in a DOM container. React uses `loadStripe` outside component render and `EmbeddedCheckoutProvider` with `EmbeddedCheckout` from `@stripe/react-stripe-js`. Avoid nesting Checkout’s iframe inside another iframe because some methods require redirects for confirmation.
- **Show a return page** — Retrieve the Session using the ID in the return URL. The guide displays success for `complete` and remounts Checkout for `open` after a failed or canceled attempt. Redirect-based methods can first take the customer through an intermediate authorization page.

> [!warning] Session completion and payment success
> The return-page guide describes `complete` as payment success and `open` as failure or cancellation. These are instructions for the example’s return UI. The existing Checkout concept records the broader Session semantics. An `open` Session can still be in progress, and payment processing can continue after `complete`. For paid fulfillment, retain the separate server-side payment-status and asynchronous outcome checks.

- **Show a return page — Ruby and JavaScript examples** — The Ruby endpoint uses `/session-status`, while JavaScript requests `/session_status`. The JavaScript sample checks `session.status` directly on the fetch response without parsing its JSON body. The Ruby response also omits the optional `payment_status` mentioned in the JavaScript comment.
- **Handle post-payment events** — Listen for `checkout.session.completed` through webhooks. Stripe warns that fulfilling solely from the success page is unreliable. The guide links to further fulfillment guidance without supplying a complete delayed-payment fulfillment procedure.
- **Test your integration — Bank debits** — The BECS and SEPA Direct Debit success scenarios move the confirmed PaymentIntent from `processing` to `succeeded` after three minutes. A separate SEPA test moves it from `processing` to `requires_payment_method`. These are test scenarios and timings. The other test tables cover cards, wallets, bank redirects and vouchers.
- **Apple Pay and Google Pay** — Enable the wallets in payment method settings, register the domain and serve the application over HTTPS in development and production. Apple Pay is enabled by default. Its button requires Safari 17 or later or iOS 17 or later and a valid card registered with Apple Pay. Google Pay requires Chrome 61 or newer and a valid card registered with Google Pay.
- **Apple Pay and Google Pay — Regional testing** — India-based Stripe accounts do not support Google Pay. For accounts based outside India, customers with Indian IP addresses can test Google Pay in a sandbox but cannot use it in live mode. Apple Pay does not display for Indian IP addresses in any mode.
- **Optional: Create products and prices — Dashboard** — Precreated Prices can be referenced by ID and quantity. A multi-currency Price lets Checkout present the customer’s local currency when supported. Each sandbox-to-live product copy creates a separate live product. Later sandbox changes do not propagate to existing copies.
- **Optional: Prefill customer data [Server-side]** — Pass `customer_email` when creating the Session to prefill an email already collected from the customer.
- **Save payment methods to charge them off-session** — One-time payment methods are unavailable for future use by default. Set `payment_intent_data.setup_future_usage=off_session` to save for later charges. Subscription mode automatically saves the method for subsequent payments. Stripe recommends consulting legal and privacy teams before implementing `setup_future_usage`.
- **Save payment methods to prefill them in Checkout** — Checkout offers Link by default. For merchant-managed saving in `payment` or `subscription` mode, `saved_payment_method_options.payment_method_save=enabled` displays an optional consent checkbox. Checking it saves the method with `allow_redisplay=always` without requiring `setup_future_usage`. Without that option or consent, methods saved through subscription mode or `setup_future_usage` have `allow_redisplay=limited` and do not prefill returning purchases. Checkout only prefills saved cards.
- **Save payment methods to prefill them in Checkout — Use the Accounts v2 API to represent customers** — Merchant-managed `payment_method_save` requires a `Customer` or customer-configured `Account`. For a new customer, set `customer_creation=always` or the Session saves neither the customer nor the method. The guide describes Accounts v2 as generally available to Connect users and in public preview for other Stripe users. Preview participants must specify a preview version in code. The Dashboard enrollment option is **Reusable payment methods for Global Payouts**.
- **Let customers remove saved payment methods** — Enable `saved_payment_method_options.payment_method_remove` when creating the Session. The examples use `customer_account` for Accounts v2 and `customer` for Customers v1. Removal is blocked when the method is tied to an active subscription and the customer lacks a saved default for invoice and subscription payments.
- **Optional: Separate authorization and capture [Server-side]** — The guide describes authorizing a card first and capturing funds later. It links to a separate hold guide for implementation details.

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-accept-a-payment-variant-66e2b44856-2026-11-07|payments/accept-a-payment?payment-ui=checkout&ui=embedded-page · 2026-11-07]]
