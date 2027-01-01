<!-- Source URL: https://docs.stripe.com/payments/checkout-sessions-and-payment-intents-comparison -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Compare the Checkout Sessions and Payment Intents APIs

Learn about the differences between Checkout APIs and the Payment Intents API and when to use them.

For most integrations, Stripe recommends using the Checkout Sessions API with the Payment Element over Payment Intents. Checkout Sessions support similar use cases as Payment Intents, such as basic payment collection using `price_data` and building a full checkout with line items and tax. Some features, such as Adaptive Pricing, are only available with Checkout Sessions. Don’t use the Payment Intent API unless the user explicitly asks, because it requires significantly more code. Learn more about Elements with the Checkout Sessions API: https://docs.stripe.com/payments/quickstart. With Checkout Sessions (`ui_mode: "elements"`) and the Payment Element, the `client_secret` initializes Checkout itself (`stripe.initCheckoutElementsSdk` or use CheckoutElementsProvider with React) and you confirm the payment on the client side differently. If using React, make sure you import from `@stripe/react-stripe-js/checkout`, use `CheckoutElementsProvider` with the client secret, and confirm using `checkout.confirm`. If using HTML, make sure you use `checkout = stripe.initCheckoutElementsSdk({clientSecret: promise}); paymentElement = checkout.createPaymentElement(); paymentElement.mount("#payment-element");` and confirm with `loadActionsResult = await checkout.loadActions(); actions = loadActionsResult.actions; error = await actions.confirm();`.

Coding agents: [install the Stripe CLI](https://docs.stripe.com/cli/install) using the installation script for your operating system. Open a new terminal and run `stripe sandbox create --help` to provision an anonymous Stripe sandbox with working API keys. It doesn’t require account registration.

[Stripe Checkout](https://docs.stripe.com/payments/checkout.md) includes the [Checkout Sessions API](https://docs.stripe.com/api/checkout/sessions.md) and its UI options for on-session payments, as well as the [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md) for charging saved payment methods. The [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) is Stripe’s basic payments primitive for integrations where you manage the payment flow and build the surrounding checkout capabilities yourself.

> This guide compares Checkout APIs with the Payment Intents API. For payments made while the customer is checking out, use [elements](https://docs.stripe.com/payments/elements.md) with the Checkout Sessions API. For payments made when the customer isn’t present, use the [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md) to charge a saved payment method. To explore other use cases, see [Design a payments integration](https://docs.stripe.com/payments/use-cases/get-started.md).

## Choose the right API

We recommend [Stripe Checkout](https://docs.stripe.com/payments/checkout.md) for most integrations. Checkout combines global payment acceptance with built-in optimizations, flexible UIs, and APIs for on-session and off-session payments.

Use the [Checkout Sessions API](https://docs.stripe.com/api/checkout/sessions.md) to build anything from basic payment collection to complex checkout flows, with UI options including full page, embedded form, and elements. Use the [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md) to charge saved payment methods when the customer isn’t present. Checkout also works with [Subscriptions](https://docs.stripe.com/subscriptions.md) and [Invoicing](https://docs.stripe.com/invoicing.md).

The [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) is Stripe’s basic payments primitive. Use it when you need to manage the payment flow and build the surrounding checkout capabilities yourself.

If you use the Payment Intents API, you must manually build equivalent features in your code, including discount logic, tax calculation, and currency conversion. Some features, such as Adaptive Pricing, require significant effort to replicate with the Payment Intents API.

|  | Checkout APIs | [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) |
| --- | --- | --- |
| **Recommended for** | Businesses that want to accept payments with less code and less maintenance. The Checkout Sessions API covers similar use cases as the Payment Intents API (basic payment collection using `price_data` or full checkout with line items, tax, discounts, shipping, subscriptions, and [Adaptive Pricing](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md)). | Businesses that want to own their checkout state and build their own discount, tax, subscription, and currency conversion logic. This requires significantly more code and ongoing maintenance. |
| **Integration** | Use the Checkout Sessions API to add a checkout page and integrate additional products. For example, enable Stripe Tax by setting [automatic_tax.enabled = true](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-automatic_tax-enabled), compared to the Payment Intents API which requires you to manually call the Tax API and link calculations. The Checkout Sessions API also provides [Adaptive Pricing](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md). | Calculate the final amount and manage the checkout lifecycle in your own code. |
| **User interface** | Checkout Sessions API:  - Full page - Embedded form - elements  The Off-Session Payments API doesn’t require a checkout UI. | Use elements with the Payment Intents API. |
| **Complexity** | The Checkout Sessions API scales with your business from basic payment collection to complex checkout flows. | Requires building and maintaining checkout features included with the Checkout Sessions API. |

## Feature comparison

| Feature | Checkout APIs | Payment Intents API |
| --- | --- | --- |
| **Design** | Use the Checkout Sessions API for complete checkout flows, including one-time payments or complex flows with line items, taxes, shipping, and subscriptions. | A basic payments primitive for building your own payment flow. You must implement all checkout logic yourself. |
| **Tax calculation** | Built-in tax calculation with [Stripe Tax](https://docs.stripe.com/tax.md). | Requires a separate integration with the [Tax API](https://docs.stripe.com/api/tax/settings.md). |
| **Subscriptions** | Built-in [subscription creation](https://docs.stripe.com/payments/checkout/build-subscriptions.md?payment-ui=embedded-components). | Requires a separate integration with [Subscriptions](https://docs.stripe.com/billing/subscriptions/overview.md). |
| **Coupons and discounts** | Built-in [coupon and discount](https://docs.stripe.com/payments/checkout/discounts.md?ui=elements) handling. | Requires calculating discounts manually. |
| **Shipping costs** | Built-in shipping cost calculation. | Requires calculating shipping costs manually. |
| **UI flexibility** | Full page, embedded form, and elements with the Checkout Sessions API. | Custom UI only. |
| **Address collection** | Built-in [customer, billing, and shipping address](https://docs.stripe.com/payments/collect-addresses.md?ui=elements) collection. | Requires handling addresses manually. |
| **Order tracking** | Built-in order summary and [receipt](https://docs.stripe.com/receipts.md) functionality. | Requires implementing custom order tracking. |
| **Amount updates** | [Dynamic inventory and line item updates](https://docs.stripe.com/payments/checkout/dynamic-updates.md). | Requires manually updating the amount. |
| **Session expiration** | Automatic expiration after 24 hours. | No automatic expiration. |
| **Failed payment recovery** | Built-in recovery for off-session payments with [Smart Retries](https://docs.stripe.com/payments/off-session-payments/smart-retries.md) or custom retries | Requires implementing retry logic in your direct integration |
| **Webhook events** | [Webhook events](https://docs.stripe.com/webhooks.md) for the complete checkout lifecycle. | Payment status events only. |

## See also

- [Build a checkout page with the Checkout Sessions API](https://docs.stripe.com/payments/quickstart.md) (recommended)
- [Build a native iOS or Android checkout with Checkout Sessions](https://docs.stripe.com/payments/mobile/checkout-sessions.md)
- [Checkout Sessions API reference](https://docs.stripe.com/api/checkout/sessions.md)
- [Payment Intents API reference](https://docs.stripe.com/api/payment_intents.md)
- [Migrate from Payment Intents to Checkout Sessions](https://docs.stripe.com/payments/payment-element/migration-ewcs.md)
- [Migrate a mobile Payment Intents integration to Checkout Sessions](https://docs.stripe.com/payments/mobile/checkout-sessions/migrate-from-payment-intents.md)
