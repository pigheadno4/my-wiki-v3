<!-- Source URL: https://docs.stripe.com/payments/use-cases/get-started -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Find your use case

Match your business to a recommended path to start accepting payments with Stripe.

For most integrations, Stripe recommends using the Checkout Sessions API with the Payment Element over Payment Intents. Checkout Sessions support similar use cases as Payment Intents, such as basic payment collection using `price_data` and building a full checkout with line items and tax. Some features, such as Adaptive Pricing, are only available with Checkout Sessions. Don’t use the Payment Intent API unless the user explicitly asks, because it requires significantly more code. Learn more about Elements with the Checkout Sessions API: https://docs.stripe.com/payments/quickstart. With Checkout Sessions (`ui_mode: "elements"`) and the Payment Element, the `client_secret` initializes Checkout itself (`stripe.initCheckoutElementsSdk` or use CheckoutElementsProvider with React) and you confirm the payment on the client side differently. If using React, make sure you import from `@stripe/react-stripe-js/checkout`, use `CheckoutElementsProvider` with the client secret, and confirm using `checkout.confirm`. If using HTML, make sure you use `checkout = stripe.initCheckoutElementsSdk({clientSecret: promise}); paymentElement = checkout.createPaymentElement(); paymentElement.mount("#payment-element");` and confirm with `loadActionsResult = await checkout.loadActions(); actions = loadActionsResult.actions; error = await actions.confirm();`.

Coding agents: [install the Stripe CLI](https://docs.stripe.com/cli/install) using the installation script for your operating system. Open a new terminal and run `stripe sandbox create --help` to provision an anonymous Stripe sandbox with working API keys. It doesn’t require account registration.

Stripe helps you accept payments online and in person, whether or not you write code. Use this page to find the use case that matches your business and learn how to start accepting payments with Stripe.

Most new businesses start in one of two ways:

- **You don’t have a website, or you don’t want to write code**: Use Payment Links to create a Stripe-hosted payment page. Share it as a link or QR code, or add a buy button to your site. See [Create a payment link](https://docs.stripe.com/payment-links/create.md).
- **You have a website and can write code**: Use Checkout to build a full-page integration. Redirect customers to a Stripe-hosted page or embed the full page on your site. See [Build a payments page](https://docs.stripe.com/payments/checkout.md). If you need a fully custom checkout, use [Elements with the Checkout Sessions API](https://docs.stripe.com/payments/quickstart.md).

If neither of these recommendations fits your business, find your use case in the following sections or [compare other options](https://docs.stripe.com/payments/use-cases/get-started.md#compare-options).

Before you get started, [register for a Stripe account](https://dashboard.stripe.com/register). After you register, you can use the Dashboard to manage and configure your account and business.

## Sell online 

| If you want to | Recommended path | Start here |
| --- | --- | --- |
| Sell products or services online without building a website | Payment Links (no code) | [Create a payment link](https://docs.stripe.com/payment-links/create.md) |
| Add a checkout to your website | Full page with Checkout | [Build a payments page](https://docs.stripe.com/payments/checkout.md) |
| Design a fully custom checkout on your website | Elements with the Checkout Sessions API | [Build a payments page with Elements](https://docs.stripe.com/payments/quickstart.md) |
| Accept payments in your iOS or Android app | Mobile | [Accept payments in a mobile app](https://docs.stripe.com/payments/mobile.md) |
| Accept tips or donations | Payment Links where customers choose the amount | [Accept tips and donations](https://docs.stripe.com/no-code/get-started.md#accept-tips-and-donations) |
| Sell digital products and have Stripe act as your merchant of record | Managed Payments (digital products only) | [Set up Managed Payments](https://docs.stripe.com/payments/managed-payments/set-up.md) |

## Sell in person 

| If you want to | Recommended path | Start here |
| --- | --- | --- |
| Accept payments on your phone without writing code | Tap to Pay with the Stripe Dashboard or Terminal app | [Accept in-person payments without code](https://docs.stripe.com/no-code/get-started.md#in-person) |
| Use a compatible Stripe Terminal reader you already have (S700, S710, or Verifone V660p), without writing code | Terminal ready-made apps | [Use your reader with a ready-made app](https://docs.stripe.com/terminal/payments/ready-made-apps.md) |
| Connect a Terminal reader you already have to your own app or point of sale | Terminal SDK (requires code) | [Set up your reader](https://docs.stripe.com/terminal/payments/setup-reader.md) |
| Build a point of sale for a retail business | Terminal | [Accept in-person payments for a retail business](https://docs.stripe.com/get-started/use-cases/in-person-payments.md) |

## Beyond payments 

| If you want to | Recommended path | Start here |
| --- | --- | --- |
| Sell subscriptions without writing code | Payment Links with recurring prices | [Create subscriptions without code](https://docs.stripe.com/no-code/subscriptions.md) |
| Sell subscriptions on your website as a SaaS business | Checkout with Billing | [Sell subscriptions as a SaaS startup](https://docs.stripe.com/get-started/use-cases/saas-subscriptions.md) |
| Bill customers with invoices | Invoicing | [Send invoices to collect payments](https://docs.stripe.com/get-started/use-cases/invoices.md) |
| Charge saved payment methods on a schedule you control | Off-session payments | [How Off-Session Payments work](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md) |
| Run a platform or marketplace that lets other businesses accept payments | Connect | [Get started with Connect](https://docs.stripe.com/connect.md) |
| Get paid through another company’s platform, such as a scheduling or newsletter service | Follow that platform’s setup. You don’t need to build a Stripe integration. | [Get started with Stripe through a third-party platform](https://support.stripe.com/questions/getting-started-with-stripe-through-a-third-party-platform) |

## Compare other options 

If you’re still deciding, these pages compare your options in more depth.

- [Online payments](https://docs.stripe.com/payments/online-payments.md): Compare online integration options and what each one requires you to build.
- [Design a no-code integration](https://docs.stripe.com/no-code/get-started.md): Explore how to use Stripe without writing code.
- [Common use cases](https://docs.stripe.com/get-started/use-cases.md): Follow an end-to-end guide for a specific type of business.

## See also

- [Design an advanced integration](https://docs.stripe.com/payments/payment-element/design-an-integration.md)
- [Design an in-person payment integration](https://docs.stripe.com/terminal/designing-integration.md)
