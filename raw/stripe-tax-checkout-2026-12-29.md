<!-- Source URL: https://docs.stripe.com/tax/checkout -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Collect tax with Checkout

Learn how to automatically calculate taxes using Stripe Checkout.

If you sell digital products, [Managed Payments](https://docs.stripe.com/payments/managed-payments/tax-compliance.md) transfers tax liability to Stripe, making us responsible for handling sales tax, VAT, and GST globally.

Stripe Tax automatically calculates taxes on purchases and *subscriptions* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis) during a Checkout Session. If you haven’t integrated with Stripe Checkout, start with the [Accept a Payment guide](https://docs.stripe.com/checkout/quickstart.md) first.

For a native mobile integration, start with [Build an in-app checkout with Checkout Sessions](https://docs.stripe.com/payments/mobile/checkout-sessions.md).

Before you start, confirm that your Stripe Tax settings are complete.

## Choose your integration

| **Integration** | **Description** |
| --- | --- |
| [Checkout page](https://docs.stripe.com/tax/checkout/page.md) | Use a full hosted page or embedded full page for a prebuilt UI. |
| [Elements](https://docs.stripe.com/tax/checkout/elements.md) | Use Elements with the Checkout Sessions API for full control over the payment form layout. |
| [Mobile Checkout Elements](https://docs.stripe.com/payments/mobile/checkout-sessions/collect-taxes.md) | Calculate and display tax in your iOS, Android, or React Native app using Checkout Sessions. |
| [Collect tax IDs with Checkout](https://docs.stripe.com/tax/checkout/tax-ids.md) | Collect VAT and other customer tax IDs during checkout. |

## See also

- [Adaptive Pricing and Stripe Tax](https://docs.stripe.com/tax/calculating/adaptive-pricing.md)
- [Test your tax integration](https://docs.stripe.com/tax/testing.md)
