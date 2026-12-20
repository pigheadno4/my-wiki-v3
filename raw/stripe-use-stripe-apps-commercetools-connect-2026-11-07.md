<!-- Source URL: https://docs.stripe.com/use-stripe-apps/commercetools-connect -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Commercetools Connect

Integrate Stripe Payments with Commercetools using one of two apps built on the Commercetools Connect framework.

Because of the composability of Commercetools, you can choose between two integration paths to address your specific needs and technical requirements. These paths are also SAQ-A eligible for PCI compliance.

The Stripe apps for Commercetools enable:

- **Payments**: Support for automatic and manual capture and refunds. The integration maps the Payment Intent API and payment events to the Commercetools payment schema.

- **Saved payment methods**: Customers can select their saved payment methods directly from the Payment Element using [Customer Sessions](https://docs.stripe.com/api/customer_sessions.md).

- **E-commerce workflow**: The apps support payment integration and provide mapping and automation triggered after order creation. This updates payment and order statuses in Commercetools.

- **Deferred-based intent**: Both apps use [deferred-based intent](https://docs.stripe.com/payments/accept-a-payment-deferred.md) and server-side confirmation PaymentIntent logic. Payment methods compatible with dynamic payment method and deferred-based PaymentIntent approaches are automatically supported.

- **Subscriptions:** The app for Composable Commerce supports flat-rate and tiered [pricing models](https://docs.stripe.com/products-prices/pricing-models.md), allowing merchants to configure recurring products in the Commercetools merchant center and use Stripe billing and invoicing.

## App for Commercetools prebuilt checkout

The Commercetools prebuilt checkout supports the Stripe [Payment Element](https://docs.stripe.com/payments/payment-element.md) natively. You can access this integration through the [Stripe Payment for Checkout](https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure-checkout.md).
![](https://b.stripecdn.com/docs-statics-srv/assets/stripe-checkout-commercetools.4c2250ad1cd41318c0420d9b273afb3f.png)

Commercetools Checkout

## App for Composable Commerce

To build a custom checkout for Commercetools, use the [app for Composable Commerce](https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure.md) to maintain communication between both systems. The app translates webhook events between both systems, and supports integration with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout](https://docs.stripe.com/elements/express-checkout-element.md).
![](https://b.stripecdn.com/docs-statics-srv/assets/stripe-composable-commercetools.e594bb80d87b33f4d216fc69a5254dfb.png)

Custom checkout composable commerce

## See also

- [Install and configure the Stripe Payment app for Commercetools Checkout](https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure-checkout.md)
- [Install and configure the Stripe Payment Composable app](https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure.md)
