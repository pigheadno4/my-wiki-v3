<!-- Source URL: https://docs.stripe.com/payments/online-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Online payments

Learn about your options for accepting payments online.

## Get started

Use [Checkout](https://docs.stripe.com/payments/checkout.md) to redirect customers to a prebuilt, Stripe-hosted payment page.
[Checkout quickstart](https://docs.stripe.com/checkout/quickstart.md)
## Checkout integrations

Use Payment Links to accept payments without a website, or choose a Stripe Checkout payment UI: full page, embedded form, or Elements. These integrations use the [Checkout Sessions API](https://docs.stripe.com/payments/checkout-sessions.md) and support [dynamic payment methods](https://docs.stripe.com/payments/online-payments.md#payment-methods) and [faster checkout with Link](https://docs.stripe.com/payments/online-payments.md#link).

Use [Checkout studio](https://docs.stripe.com/payments/checkout-studio.md) to launch, configure, and monitor Checkout integrations from the Dashboard without writing code.

[See the demo](https://checkout.stripe.dev/)

[Shareable payment links (No code)](https://docs.stripe.com/payment-links.md): Use Payment Links to embed or share a link to a Stripe payment page to accept payments without a website.

[Full page (Recommended)](https://docs.stripe.com/payments/accept-a-payment.md?payment-ui=checkout): Embed or redirect to a prebuilt payment page on your website.

[Embedded form](https://docs.stripe.com/checkout/form/quickstart.md): Embed a prebuilt payment form on your website.

[Elements](https://docs.stripe.com/payments/quickstart.md): Build a custom page to accept payments with built-in support for tax calculation, discounts, shipping, and currency conversion.

[Managed Payments](https://docs.stripe.com/payments/managed-payments.md): Sell digital products globally with the Stripe merchant of record solution for tax, fraud, disputes, and support.

[Mobile Checkout Elements (Private preview)](https://docs.stripe.com/payments/mobile/checkout-sessions.md): Build a native checkout flow in your mobile app with built-in support for tax calculation, shipping, and currency conversion.

## Add payment methods 

Accept more payment methods to help your business expand its global reach and improve checkout conversion.

[Dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md): Simplify your payment methods code by dynamically ordering and displaying payment methods.

[Configure payment methods in Checkout studio (Public preview)](https://docs.stripe.com/payments/checkout-studio/how-it-works.md): Use Checkout studio to manage the payment methods you use in your Checkout integration.

[A/B test payment methods](https://docs.stripe.com/payments/a-b-testing.md): Launch an A/B test for a new payment method in the Dashboard.

[Payment method rules](https://docs.stripe.com/payments/payment-method-rules.md): Control when payment methods are available to your customers.

[Payment method configurations](https://docs.stripe.com/payments/payment-method-configurations.md): Create different sets of payment methods to display to customers based on specific checkout scenarios.

## Add Link for faster checkout 

Use [Link](https://docs.stripe.com/payments/link.md) to let your customers select a saved payment method at checkout instead of entering payment information. Your customers can save their credit cards, debit cards, or US bank accounts for faster checkout at any Link-enabled business. Link also lets you accept [Instant Bank Payments](https://docs.stripe.com/payments/link/instant-bank-payments.md) and [Klarna](https://docs.stripe.com/payments/link/klarna.md).

[Link with Checkout](https://docs.stripe.com/payments/link/checkout-link.md): Use Link with the Stripe prebuilt payment page.

[Link with Elements](https://docs.stripe.com/payments/link/elements-link.md): Embed Link into your custom payment page for faster checkout.

[Link with Mobile Elements](https://docs.stripe.com/payments/link/mobile-payment-element-link.md): Add Link to your native iOS, Android, and React Native apps.

## Advanced integrations

These integrations use the [Payment Intents API](https://docs.stripe.com/payments/payment-intents.md), a lower-level API for building your own checkout flow. You build and maintain checkout features yourself, including tax, discounts, shipping, and currency conversion.

[Elements](https://docs.stripe.com/payments/quickstart-payment-intents.md): Use Stripe Elements with the Payment Intents API to design a custom page to collect payments.

[Mobile app payments](https://docs.stripe.com/payments/mobile/quickstart.md): Use the Mobile Payment Element to accept payments in your iOS, Android, or React Native app.

See the [pricing page](https://stripe.com/pricing) for pricing and fee information.
