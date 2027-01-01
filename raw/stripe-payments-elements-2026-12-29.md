<!-- Source URL: https://docs.stripe.com/payments/elements -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Elements

Create your own checkout flows with prebuilt UI components.

For most integrations, Stripe recommends using the Checkout Sessions API with the Payment Element over Payment Intents. Checkout Sessions support similar use cases as Payment Intents, such as basic payment collection using `price_data` and building a full checkout with line items and tax. Some features, such as Adaptive Pricing, are only available with Checkout Sessions. Don’t use the Payment Intent API unless the user explicitly asks, because it requires significantly more code. Learn more about Elements with the Checkout Sessions API: https://docs.stripe.com/payments/quickstart. With Checkout Sessions (`ui_mode: "elements"`) and the Payment Element, the `client_secret` initializes Checkout itself (`stripe.initCheckoutElementsSdk` or use CheckoutElementsProvider with React) and you confirm the payment on the client side differently. If using React, make sure you import from `@stripe/react-stripe-js/checkout`, use `CheckoutElementsProvider` with the client secret, and confirm using `checkout.confirm`. If using HTML, make sure you use `checkout = stripe.initCheckoutElementsSdk({clientSecret: promise}); paymentElement = checkout.createPaymentElement(); paymentElement.mount("#payment-element");` and confirm with `loadActionsResult = await checkout.loadActions(); actions = loadActionsResult.actions; error = await actions.confirm();`.

Coding agents: [install the Stripe CLI](https://docs.stripe.com/cli/install) using the installation script for your operating system. Open a new terminal and run `stripe sandbox create --help` to provision an anonymous Stripe sandbox with working API keys. It doesn’t require account registration.

[Stripe Elements](https://stripe.com/payments/elements) is a set of prebuilt UI components for building your web checkout flow. It’s available as a feature of [Stripe.js](https://docs.stripe.com/js.md), our foundational JavaScript library for building payment flows. Stripe.js tokenizes sensitive payment details within an Element without ever having them touch your server.

- [Global payment methods](https://docs.stripe.com/payments/payment-methods/overview.md): Access to over 100 global payment methods, including wallets like [Apple Pay](https://docs.stripe.com/apple-pay.md).

- [Link](https://docs.stripe.com/payments/link.md): Help your customers check out faster by letting them select a saved payment method at checkout instead of entering payment information.

- [Saved payment methods](https://docs.stripe.com/payments/save-customer-payment-methods.md): Save, reuse, and manage cards and bank accounts with built-in features.

- Compliance: Stripe provides a globally compliant interface and handles requirements for displaying mandates and consent notices to customers.

- Up-to-date forms: Localized forms with built-in error handling. Stripe keeps each payment method provider’s requirements up to date.

- [Address collection](https://docs.stripe.com/payments/advanced/collect-addresses.md?payment-ui=elements): Collect full or partial billing addresses with any payment method.

- [Appearance customization](https://docs.stripe.com/elements/appearance-api.md?api-integration=paymentintents): Customize the look and feel of Elements to match the design of your site.

- Additional features, such as [CVC recollection](https://docs.stripe.com/payments/finalize-payments-on-the-server.md#enforce-cvc-recollection) and [control over which card brands and funding types you accept](https://docs.stripe.com/payments/customize-payment-methods.md#filter-card-brands-and-funding-types).

The feature guides linked in this list describe how to use Elements with the Payment Intents API. If you use Elements with the Checkout Sessions API, start with the [Elements quickstart](https://docs.stripe.com/payments/quickstart.md) and see the [Stripe Checkout](https://docs.stripe.com/payments/checkout.md) guides.

[Explore the demo](https://checkout.stripe.dev/elements)

## Get started

If you don’t see your Element below, find more in the [Stripe.js API reference](https://docs.stripe.com/js/element/other_element).

[Payment Element](https://docs.stripe.com/payments/payment-element.md): Accept a payment with one or multiple payment methods securely, including cards.

[Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md): Display popular Wallets like Apple Pay, Google Pay, and PayPal.

[Contact Details Element](https://docs.stripe.com/payments/elements/contact-details-element.md): Link auto-fills your customers’ payment and shipping details to reduce friction and deliver an easy and secure checkout experience.

[Address Element](https://docs.stripe.com/elements/address-element.md): Collect address information and display Link saved addresses.

[Payment Method Messaging Element](https://docs.stripe.com/elements/payment-method-messaging.md): Automatically inform customers about available Buy now, Pay later plans.

[Currency Selector Element (Checkout Session API only)](https://docs.stripe.com/elements/currency-selector-element.md): Let customers pay in their local currency with Adaptive Pricing.

[Tax ID Element](https://docs.stripe.com/elements/tax-id-element.md): Collect business tax IDs for invoices and VAT refunds.

## Compatible APIs

Stripe recommends using the [Checkout Sessions API](https://docs.stripe.com/api/checkout/sessions.md) with the Payment Element. This integration lets you set up basic payments with `price_data` or full checkout logic with line items, tax, discounts, shipping, subscriptions, or [Adaptive Pricing](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md). Build a [checkout page with the Checkout Sessions API](https://docs.stripe.com/payments/quickstart.md).

If you need to own your checkout flow end-to-end and build these features yourself, you can use the [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) with the Payment Element. This integration lets you pass in a final amount and build all checkout logic yourself, including tax calculation, discounts, shipping, subscriptions, and currency conversion. Build a [custom integration with the Payment Intents API](https://docs.stripe.com/payments/advanced.md).

(See full diagram at https://docs.stripe.com/payments/elements)

```text
[Checkout Sessions API] --> [Customer]
[Checkout Sessions API] --> [Shipping]
[Checkout Sessions API] --> [Taxes]
[Checkout Sessions API] --> [Discounts and coupons]
[Checkout Sessions API] --> [Payment]
[Payment Intents API] --> [Payment]
```
