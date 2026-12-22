---
title: "Stripe — Accept a Payment with the Payment Element and Checkout Sessions"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/accept-a-payment?payment-ui=elements&api-integration=checkout"
raw_files:
  - "stripe-payments-accept-a-payment-variant-4a413a7044-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 web guide recommends Checkout Sessions with the Payment Element for most integrations. It shows how to create a Session with `ui_mode=elements` on the server, initialize Checkout with the Session’s `client_secret`, display order details and confirm payment in HTML and JavaScript or React. It also covers customer information, iframe restrictions, payment testing and copying sandbox products to live mode.

## Key takeaways and detail locators

- **Server setup and Session creation** (`Set up the server [Server-side]`, `Create a Checkout Session [Server-side]`). The server walkthrough requires a Stripe account. The introductory anonymous sandbox instructions concern sandbox provisioning. The server creates a Checkout Session and returns its `client_secret` to the front end. The guide describes a 24-hour lifetime from creation. The payment examples use `ui_mode=elements`, line-item quantities, inline `price_data` or existing Price IDs, and a `return_url`. The optional `integration_identifier` separates performance metrics across integrations or customer segments.
- **Browser dependencies** (`Set up the front end [Client-side]`). The HTML instructions require loading Stripe.js directly from `js.stripe.com` for PCI compliance and prohibit bundling or self-hosting the script. The optional npm loader requires version 7.0.0 or later for HTML and JavaScript. The React walkthrough requires React Stripe.js 5.0.0 or later and the Stripe.js loader 8.0.0 or later.
- **Initialization and order display** (`Initialize Checkout [Client-side]`). HTML uses `stripe.initCheckoutElementsSdk({clientSecret})` and reads Session data through `actions.getSession()` after `checkout.loadActions()` succeeds. React passes the Stripe instance and Session secret to `CheckoutElementsProvider` and reads state through `useCheckoutElements()` from `@stripe/react-stripe-js/checkout`. Both examples render `lineItems` and `total` in merchant-built UI.
- **Customer email** (`Collect customer email [Client-side]`). Completing a Session requires a valid email. The Contact Details Element collects and validates it. Stripe validates email supplied through `customer_email`, `customer_account` or `customer` at Session creation, and customers cannot edit that prefill on the checkout page. Use `defaultValues.email` at initialization for an editable prefill. An already validated email can also be supplied through `updateEmail` or confirmation.
- **Payment Element and transport** (`Collect payment details [Client-side]`). Mount the Payment Element in the checkout form. Stripe advises against nesting it in another iframe because some payment methods redirect for confirmation. If an iframe is used to accept Apple Pay or Google Pay, it must have `allow="payment *"`. Testing can use HTTP, but accepting live payments requires HTTPS.
- **Submission** (`Submit the payment [Client-side]`). The examples disable payment when `canConfirm` is false and display returned confirmation errors. HTML calls `actions.confirm()` after successfully loading actions. React calls `checkoutState.checkout.confirm()` after the hook reaches its success state and disables the button while submission is pending.
- **Billing and shipping** (`Collect a billing address`, `Using the Billing Address Element`, `Collect partial billing addresses`, `Collect a shipping address`). The Payment Element collects minimal required billing details by default. The complete Billing Address Element flow uses `billing_address_collection=required`. Partial addresses require `billing_address_collection=auto` and manual collection. To avoid duplicate fields, set `fields.billingDetails` to `never` only for the details collected separately. Shipping collection requires `shipping_address_collection.allowed_countries` with two-letter ISO country codes.
- **Address updates** (`Using a custom form`, `Use a custom form`, `Listen for Checkout Session changes`, `Sync billing and shipping addresses`). A separate address step can call `updateBillingAddress` or `updateShippingAddress` on submission. Otherwise, pass `billingAddress` or `shippingAddress` to `confirm`. Session changes let the merchant refresh displayed shipping costs and totals. When both Address Elements are present, `syncAddressCheckbox` controls which one displays the synchronization checkbox, with billing as the default.
- **Test outcomes** (`Test your integration`, `Cards`, `Bank redirects`, `Bank debits`). The guide covers authentication, declines and immediate or delayed outcomes. In the SEPA Direct Debit failure test using `AT861904300235473202`, the PaymentIntent moves from `processing` to `requires_payment_method`. The successful BECS and SEPA debit examples describe a transition from `processing` to `succeeded` after three minutes in testing.
- **Catalog and live copies** (`Optional: Create products and prices` > `Dashboard`). Products and Prices can be created in advance. A multi-currency Price lets Checkout present the customer’s local currency when the Price supports it. Each Dashboard copy of a sandbox product creates a separate live product. Later sandbox changes do not propagate to existing live copies.
- **Additional options** (`Optional: Filter card brands and funding types [Server-side]`, `Optional: Separate authorization and capture [Server-side]`, `Optional: Save payment method details`, `Optional: Order fulfillment`). The guide describes setting card restrictions at Session creation and authorizing a card before capturing funds later. It links to separate procedures for saving payment details and receiving fulfillment notifications.

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-accept-a-payment-variant-4a413a7044-2026-11-07|payments/accept-a-payment?payment-ui=elements&api-integration=checkout · 2026-11-07]]
