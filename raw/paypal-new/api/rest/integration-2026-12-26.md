<!-- Source URL: https://developer.paypal.com/api/rest/integration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate PayPal REST APIs
---

# Integrate PayPal REST APIs (/api/rest/integration)



Use PayPal REST APIs to accept payments and manage orders and carts. Integrate the Commerce Cart API or the Orders v2 API, or migrate an existing Orders or Payments integration from v1 to v2.

## Know before you code [#know-before-you-code]

If you're a first-time user, see [Get started with PayPal REST APIs](/api/rest/) to get your client ID, client secret, and access token. PayPal's [Postman collection](https://www.postman.com/paypal/paypal-public-api-workspace/collection/ujhlb45/paypal-apis) has the latest request payloads for the PayPal APIs.

> **Important:** Call PayPal REST APIs from your server, not from the browser or the client side, so your client secret stays private.

## How PayPal REST APIs work [#how-paypal-rest-apis-work]

PayPal REST APIs authenticate with OAuth 2.0 access tokens and return JSON responses. Exchange your client ID and client secret for an [access token](/api/rest/authentication), then call the API from your server. Use the sandbox base URL `api-m.sandbox.paypal.com` for testing, and switch to your live credentials and the live base URL `api-m.paypal.com` to go live. Subscribe to [webhooks](/api/rest/webhooks/) for events that happen outside your system.

## Integration guides [#integration-guides]

Choose a guide to integrate with a PayPal API or to migrate an existing integration.

### Integrate [#integrate]

Choose the guide that matches who starts the checkout.

| Guide                                                        | Description                                                                 |
| ------------------------------------------------------------ | --------------------------------------------------------------------------- |
| [Commerce Cart API](/api/rest/integration/commerce-cart-api) | Create, update, and complete shopping carts for agent-initiated checkout.   |
| [Orders v2 API](/api/rest/integration/orders-api)            | Create, update, authorize, and capture orders for buyer-initiated checkout. |

### Migrate [#migrate]

Upgrade an existing API integration.

| Guide                                                                             | Description                                                                                          |
| --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| [Orders v1 to v2 migration](/api/rest/integration/orders-api/v1-v2-migration)     | Upgrade an existing Orders v1 integration to Orders v2.                                              |
| [Payments v1 to v2 migration](/api/rest/integration/payments-api/v1-v2-migration) | Upgrade an existing Payments v1 integration to Orders v2 and Payments v2. Payments v1 is deprecated. |

## See also [#see-also]

Explore the API references for PayPal REST APIs, including APIs that don't have a guide in this section.

* **[Invoices v2 API reference](/api/invoicing/v2/):** Create, send, and manage invoices.
* **[Orders v2 API reference](/api/orders/v2/):** Create, update, authorize, and capture orders.
* **[Payment Method Tokens v3 API reference](/api/payment-tokens/v3/):** US only: Save payment methods to the vault for future transactions.
* **[Payments v2 API reference](/api/payments/v2/):** Show, capture, void, reauthorize, and refund payments.
* **[Payouts v1 API reference](/api/payments.payouts-batch/v1/):** Send payments to multiple PayPal or Venmo recipients.
* **[Subscriptions v1 API reference](/api/subscriptions/v1/):** Create plans and subscriptions for recurring payments.
* **[Transaction Search v1 API reference](/api/transaction-search/v1/):** Get the transaction history for a PayPal account.
* **[Webhooks overview](/api/rest/webhooks/):** Receive notifications when events happen in your PayPal account.
