---
title: "Stripe — Build a payment page with multiple Elements"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/elements/build-a-payment-page"
raw_files:
  - "stripe-payments-elements-build-a-payment-page-2026-11-07.md"
tags: [stripe, elements]
---

## Overview

The November 7, 2026 web integration guide shows how to combine Express Checkout, Address and Payment Elements on one payment-mode Checkout Session. Customers can choose a supported wallet or a traditional payment form, with one confirmation path per checkout.

## Key takeaways and detail locators

- Create the Checkout Session on the server with `mode=payment` and `ui_mode=elements`. Return the `client_secret` to the browser without logging it or exposing it in a URL. The USD price and US, CA and GB shipping destinations are examples. (L31–57)
- In HTML, initialize one Checkout instance with `stripe.initCheckoutElementsSdk` and create all three Elements from it. Its `appearance` settings apply across the Elements. In React, import from `@stripe/react-stripe-js/checkout`, supply the client secret to `CheckoutElementsProvider` and confirm with `checkout.confirm()`. (L9, L61–76)
- Mount Express Checkout first. Wallet buttons depend on availability in the customer’s browser. When both payment components are present, Apple Pay and Google Pay appear only in Express Checkout. The example shows a separator only when a wallet is available. (L29, L80–102)
- Mount Address before Payment so the Payment Element can hide redundant billing fields. Configure shipping countries on the server through `shipping_address_collection.allowed_countries`. Choose `createShippingAddressElement()` or `createBillingAddressElement()` as appropriate. Shipping doubles as billing unless the customer supplies a separate billing address through the Payment Element. (L106–131)
- In HTML, both confirmation handlers call `checkout.loadActions()` and check for errors. The wallet handler passes the `confirm` event as `expressCheckoutConfirmEvent` to `actions.confirm()`. The wallet supplies payment and address details independently of the other two Elements. After wallet confirmation, Stripe redirects the customer to `return_url`. (L134–156)
- The form handler calls `actions.confirm()` without arguments. It automatically includes the collected address and payment details. The example disables submission while processing and re-enables it on error. (L158–183, L208–214)
- Optionally mount Contact Details before Address to collect email for Link authentication and enable payment and address autofill for returning customers. (L236–245)
- Test card success, authentication and decline scenarios. Test wallets in a supported browser with a test payment method configured. Check `shipping_details` after confirmation, billing-field visibility and whether only one confirmation occurs. (L216–234)

## Related

- [[stripe]]
- [[stripe-elements]]

## Raw Sources

- [[raw/stripe-payments-elements-build-a-payment-page-2026-11-07|payments/elements/build-a-payment-page · 2026-11-07]]
