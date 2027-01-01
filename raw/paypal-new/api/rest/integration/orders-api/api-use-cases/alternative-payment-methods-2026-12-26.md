<!-- Source URL: https://developer.paypal.com/api/rest/integration/orders-api/api-use-cases/alternative-payment-methods.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Alternative Payment Methods
---

# Alternative Payment Methods (/api/rest/integration/orders-api/api-use-cases/alternative-payment-methods)



With alternative payment methods, customers across the globe can pay with their bank accounts, wallets, and other local payment methods instead of only relying on card or PayPal wallet.

See the [Alternative payment methods](/payment-methods) page for more information.

## Examples [#examples]

Alternative payment methods use the same API requests as the other Orders v2 API samples in PayPal Checkout and Expanded Checkout. These payment methods include Apple Pay, Google Pay, and other location-based payment methods.

### Apple Pay [#apple-pay]

Apple Pay requires a JavaScript SDK integration to work with the Orders v2 API. See the [Integrate Apple Pay with JS SDK for direct merchants](/v5/apple-pay/integrate) page for more information.

#### ApplePay flow with Orders and PayPal JS SDK [#applepay-flow-with-orders-and-paypal-js-sdk]

![ApplePay flow with Orders and PayPal JS SDK](https://www.paypalobjects.com/ppdevdocs/orders-api/orders-api-apple-pay-flow.png)

### Google Pay [#google-pay]

Google Pay requires a JavaScript SDK integration to work with the Orders v2 API, similar to Apple Pay. See the [Integrate Google Pay with JS SDK for direct merchants](/v5/google-pay/integrate) page for more information.

### Other location-based payment methods [#other-location-based-payment-methods]

There are a few other location-based payment methods that you can use while creating your order, such as Bancontact, BLIK, and eps.
