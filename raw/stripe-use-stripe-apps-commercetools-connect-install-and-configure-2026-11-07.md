<!-- Source URL: https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Install the app for Composable Commerce from your merchant center

Learn how to set up your Commercetools merchant center to install the composable connector.

Integrate Stripe Payments with Commercetools Composable Commerce, to create a custom checkout workflow that supports your business requirements and commerce storefront. For a prebuilt checkout configuration, learn about our [app for Commercetools Checkout](https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure-checkout.md).
![](https://b.stripecdn.com/docs-statics-srv/assets/stripe-connector-commercetools-connect.2c6ac48bc0d7a04ad965e71308e588cc.png)

Connector listing in Commercetools Merchant Center

## Before you begin

Before you install the Stripe Payment Composable Connector:

1. Identify the organization and project in your Commercetools instance where you want to install the connector.
2. Prepare to install and configure the connector directly from your Commercetools instance.

## Install the app

1. From the Connect Marketplace in your Commercetools instance, select the **Stripe Payment for Composable Commerce**.
2. On the Commercetools configuration page, select the region, organization, and projects in which to install the app.
3. Next, provide your environment variables and configuration details.
4. In the Stripe Dashboard, create a webhook with a test transaction URL and copy the webhook signing secret. The test transaction URL automatically updates through a post-deploy script with the correct URL upon successful authentication.

## Configure the app

Use the following installation variables to configure the connector.

| Variable | Description |
| --- | --- |
| `CTP_API_URL` | The URL for the Commercetools composable commerce API. The default value is `https://api.europe-west1.gcp.commercetools.com`. |
| `CTP_AUTH_URL` | The URL for authentication in the Commercetools platform that’s used to generate an OAuth 2.0 token. Every API call to the Commercetools composable commerce requires an OAuth 2.0 token. The default value is: `https://auth.europewest1.gcp.commercetools.com`. |
| `CTP_CLIENT_ID` | The client ID of your Commercetools composable commerce user account. The Commercetools client uses the client ID to communicate with the Commercetools composable commerce through the SDK. |
| `CTP_CLIENT_SECRET` | The client secret of the Commercetools composable commerce user account. The Commercetools client uses the client secret to communicate with the Commercetools composable commerce through the SDK. |
| `CTP_JWKS_URL` | The URL that provides the JSON Web Key Set. |
| `CTP_JWT_ISSUER` | The issuer in the JSON Web Token that’s required for the JWT validation process. |
| `CTP_PROJECT_KEY` | The key for the Commercetools composable commerce project. |
| `CTP_SCOPE` | The scope defines which endpoints the Commercetools client can access and has read and write access to. |
| `CTP_SESSION_URL` | The URL for session creation in the Commercetools platform. Apps rely on the created session to share information between the enabler and the processor. The default value is `https://session.europewest1.gcp.commercetools.com`. |
| `STRIPE_APPEARANCE_EXPRESS_CHECKOUT` | [Stripe Elements](https://docs.stripe.com/payments/elements.md) supports visual customization, allowing you to use the appearance option to match the design of your site. This value defines the appearance of the Express Checkout Element. |
| `STRIPE_APPEARANCE_PAYMENT_ELEMENT` | Stripe Elements supports visual customization, allowing you to use the appearance option to match the design of your site. This value defines the appearance of the Payment Element. |
| `STRIPE_CAPTURE_METHOD` | The Stripe capture method (manual or automatic). The default value is `automatic`. |
| `STRIPE_SECRET_KEY` | Stripe authenticates API requests using your account’s API keys. We recommend creating a [restricted access key](https://docs.stripe.com/keys.md), instead of using the default secret API key. |
| `STRIPE_WEBHOOK_ID` | The Stripe unique identifier for webhook endpoints. |
| `STRIPE_WEBHOOK_SIGNING_SECRET` | The Stripe secret key that’s used with official libraries to verify webhook signatures. This key is created in the Stripe Dashboard. |

The payment connector creates two main links:

- **Payment Connector JS Enabler Component:** The URL where the payment components are embedded (for example, `https://assets-{{uuid}}.assets.uscentral1.gcp.preview.commercetools.app/connector-enabler.es.js`)
- **Payment Connector Processor:** The URL where all webhooks are sent and transformed into payment transactions in Commercetools (for example, `https://service-{{uuid}}.uscentral1.gcp.preview.commercetools.app`)

### Extend the payment integration

If you want to build and extend the existing payment integration to meet your specific needs:

1. Use the connector codebase available on [GitHub](https://github.com/stripe/stripe-commercetools-connect-app).
2. Deploy the connector locally.
3. Update the `.env` configuration in both the processor and enabler.

By choosing this path, you’re responsible for the deployment and configuration of the connector.

## General settings

You can modify the capture mode (manual or automatic) of components generated by the Payment Connector Enabler in the payment connector configuration. The enabler manages the payment components connected to the Payment Connector Processor. The processor creates the Payment Intent in Stripe with the respective metadata, and converts webhook events into payment transactions in Commercetools.

You can modify the appearance of the Stripe Payment Element and Express Checkout Element from the app configuration.

## Webhooks

Stripe uses webhooks to notify your application when an event occurs in your account. Webhooks are useful for updating payment transactions when a customer’s bank confirms or declines a payment, or when the payment is canceled or refunded. We support the following webhooks:

| Event Type | Description |
| --- | --- |
| `charge.refunded` | If `charge.captured` is true, add a `Refund:Success` transaction to the payment in Commercetools. |
| `charge.succeeded` | If the payment hasn’t been captured, create a payment in Commercetools. If the payment was made, add an `Authorization:Success` transaction to the payment in Commercetools. |
| `payment_intent.canceled` | Add a `CancelAuthorization:Success` transaction to the payment in Commercetools. |
| `payment_intent.payment_failed` | Logs the information in the processor logs in the connector app. |
| `payment_intent.requires_action` | Logs the information in the processor logs in the connector app. |
| `payment_intent.succeeded` | You can handle this event using one of the following capture methods:
- Automatic: If `paymentIntent.capture_method` is automatic, create a payment in Commercetools, and add a `Charge:Success` transaction to it.
- Manual: If `paymentIntent.capture_method` is manual, add a `Charge:Success` transaction to the payment in Commercetools. |

## Changelog and accessing code

You can monitor changes and upgrades to the connector from the [GitHub repo](https://github.com/stripe/stripe-commercetools-connect-app/releases).

## See also

- [Using subscriptions](https://docs.stripe.com/use-stripe-apps/commercetools-connect/use-subscriptions.md)
