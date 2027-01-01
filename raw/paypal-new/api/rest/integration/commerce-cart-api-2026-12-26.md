<!-- Source URL: https://developer.paypal.com/api/rest/integration/commerce-cart-api.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: How the Commerce Cart API supports AI-powered shopping carts
description: Learn how the Commerce Cart API lets AI agents create, update and
  complete shopping carts for customers.
---

# How the Commerce Cart API supports AI-powered shopping carts (/api/rest/integration/commerce-cart-api)



Use the Commerce Cart API to help AI agents and LLM partners create and manage shopping carts on behalf of customers.

The Commerce Cart API connects LLM partners to seller storefronts through a REST interface to provide a complete checkout workflow. Your AI agent collects the items the customer wants to purchase, then creates a single cart with those items. The API returns pricing and available options. Your agent updates the shipping address, billing address, and payment preferences as needed, then completes the payment to finalize the order.

This API is designed for agent-initiated checkout. For standard buyer-initiated checkout flows that don't involve an AI agent, see the [PayPal Orders API](/api/orders/v2).

Use the Commerce Cart REST API for server-to-server communication between your AI agent and PayPal. This approach gives you full control over the cart lifecycle and works best for custom AI implementations that need to manage complex shopping flows.

> **Note:** This API is separate from Store Sync's cart integration. With the Commerce Cart API, your AI agent calls PayPal to create and manage a cart on a seller's storefront. With Store Sync, you sync cart data from your own system to PayPal. For more information about Store Sync, see the [Agentic commerce services overview](/agentic-commerce-services/about#store-sync).

> **Note:** Access to the Commerce Cart API requires an approved scope. Contact your PayPal account representative to request access.

## Key capabilities [#key-capabilities]

* Create shopping carts with items from connected seller storefronts
* Retrieve cart details including pricing, taxes, and shipping options
* Update carts by adding or removing items, changing quantities, and modifying shipping or billing addresses
* Complete payments using a PayPal wallet or cards
* Collect and manage billing address information for transactions, including at cart creation
* Request a saved payment method (vault with purchase) alongside a purchase
* Track order confirmation with seller order numbers and tracking links

## How the Commerce Cart API works [#how-the-commerce-cart-api-works]

The Commerce Cart API follows a checkout flow that moves through several cart statuses. In many flows, the cart progresses through an approval step before payment can be completed.

1. **Create cart:** Your AI agent calls the [Create a cart](/api/rest/integration/commerce-cart-api/reference#create-a-cart) endpoint with item IDs and quantities from the seller's catalog. The API returns a cart with calculated pricing, taxes, and available shipping options. The cart status is `CREATED`.

2. **Review and update:** The customer reviews cart details. Your agent can call the [Update a cart](/api/rest/integration/commerce-cart-api/reference#update-a-cart) endpoint to add or remove items, change quantities, modify the shipping or billing address, or select different shipping options. If there are validation issues or required information is missing, the cart may enter the `INCOMPLETE` status. Your agent resolves any validation issues and supplies the missing fields before the cart can proceed.

3. **Approve the cart:** Some checkout flows require the customer to approve the cart before payment can be processed. In these cases, the cart status changes to `APPROVED` after the customer authorizes the transaction. If the cart requires additional action from the payer, the status changes to `PAYER_ACTION_REQUIRED`, and your agent should extract the `payer-action` HATEOAS link from the response links array and present it to the customer for authentication and payment approval.

4. **Complete payment:** When the cart is in `CREATED` or `APPROVED` status and all required information has been provided, your agent calls the [Complete a cart payment](/api/rest/integration/commerce-cart-api/reference#complete-a-cart-payment) endpoint. The API processes the payment using the customer's PayPal wallet or a card using guest checkout, and creates a vault artifact if one was requested.

5. **Confirm the order:** On success, the cart status changes to `COMPLETED`. The API returns order confirmation details including the seller order number and links to thank-you and order tracking pages. No further modifications to the cart are possible after completion.

## Cart lifecycle [#cart-lifecycle]

A cart progresses through the following statuses during checkout:

| Status                  | Description                                                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `CREATED`               | The cart was created with items and pricing calculated and is ready for updates or to complete payment.                  |
| `APPROVED`              | The customer approved the cart and a payment method. The cart is ready for completion.                                   |
| `PAYER_ACTION_REQUIRED` | Customer action is required before checkout can continue.                                                                |
| `INCOMPLETE`            | The cart was created but is missing required information or has unresolved validation issues.                            |
| `COMPLETED`             | The payment is processed and the order is finalized. No further action is needed. You cannot perform further operations. |

> **Important:** Your AI agent needs to handle all five cart statuses, because not every cart follows the same path. The simplest flow is `CREATED` → `COMPLETED`. Some flows require customer approval and follow `CREATED` → `APPROVED` → `COMPLETED`. Check the `status` field after every API response to determine the next step. If the status is `INCOMPLETE`, resolve the missing fields before attempting payment. If the status is `PAYER_ACTION_REQUIRED`, present the `payer-action` link from the response to the customer so they can authenticate and approve the payment.

## Supported environments [#supported-environments]

| Environment | Base URL                           | Purpose                 |
| ----------- | ---------------------------------- | ----------------------- |
| Sandbox     | `https://api-m.sandbox.paypal.com` | Development and testing |
| Live        | `https://api-m.paypal.com`         | Live transactions       |

## Next steps [#next-steps]

* **[Get an access token](/api/get-started#2-get-an-access-token):** Get an access token for the PayPal REST APIs
* **[Build your first cart and payment with the Commerce Cart API](/api/rest/integration/commerce-cart-api/quick-start):** Create your first cart and complete a test payment
* **[Integrate the Commerce Cart API to build AI-powered shopping carts](/api/rest/integration/commerce-cart-api/integrate):** Complete implementation guide with cURL examples

## See also [#see-also]

* **[Commerce Cart API reference](/api/rest/integration/commerce-cart-api/reference):** Complete schema documentation with all fields and enumerations
* **[Error handling](/api/rest/integration/commerce-cart-api/reference#error-codes):** Troubleshoot common issues and error codes
* **[PayPal Orders API](/api/orders/v2):** Standard checkout API for non-AI integrations
* **[PayPal Authentication](/api/rest/authentication):** OAuth 2.0 setup and credential management
* **[Webhooks](/api/rest/webhooks):** Subscribe to payment and order events
* **[PayPal Security Guidelines](/api/rest/reference/info-security-guidelines):** Best practices for secure API integration

## Legal notices [#legal-notices]

Review the following legal notices that apply when using the Commerce Cart API.

### Fees and pricing [#fees-and-pricing]

Standard PayPal merchant fees apply to Commerce Cart API transactions. For current pricing information, see [PayPal merchant fees](https://www.paypal.com/us/webapps/mpp/merchant-fees).

### Regional availability [#regional-availability]

The Commerce Cart API is available in supported regions only. Contact your PayPal account representative to confirm availability in your target markets.

### Legal agreements [#legal-agreements]

By using the Commerce Cart API, you agree to the [PayPal User Agreement](https://www.paypal.com/us/legalhub/useragreement-full) and [Developer Agreement](https://www.paypal.com/us/legalhub/paypal/xdeveloper-full?locale.x=en_US). Review the [Privacy Statement](https://www.paypal.com/us/legalhub/privacy-full) for data handling practices.
