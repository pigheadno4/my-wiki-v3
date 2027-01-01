<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/track-payment-status.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Track payment status
badges:
  - type: neutral
    text: LIMITED
---

# Track payment status (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/track-payment-status)



After creating the order, you can track the payment status in two ways:

* [Use webhooks](#use-webhooks)
* \[Optional] [Poll for updates](#poll-for-updates)

> **Note:** **Note**: Use webhooks for real-time updates and poll the order status only if you cannot receive webhooks.

## Use webhooks [#use-webhooks]

To track the payment status using webhooks, follow these steps:

1. [Subscribe to webhook events](/api/rest/webhooks/event-names/) in your PayPal developer dashboard or through the Webhooks API. For example:
   * `PAYMENT.CAPTURE.COMPLETED` – Successful payment capture
   * `PAYMENT.CAPTURE.DENIED` – Failed payment capture
2. Define a webhook handler in your server-side application to:

   a. [Listen for incoming webhook events](/api/rest/webhooks/rest/#subscribing-a-listener-url).

   b. [Confirm receipt of the event to PayPal](/api/rest/webhooks/#receiving-the-message).

   c. [Verify the source of the event notification](/api/rest/webhooks/#verifying-the-message-received).

   d. Complete further actions based on event data.

> **Note:** **Note**: If needed, use the [List event notifications](/api/webhooks/v1#webhooks-events_list) API to retrieve all webhook events or the [Show event notification details](/api/webhooks/v1#webhooks-events_get) API to get specific event details.

Extract the order ID from the `"rel": "up"` link in the webhook payload's `resource.links` array to correlate the capture to your original order.

## Poll for updates [#poll-for-updates]

> **Note:** **Note**: Be aware of PayPal's API rate limits when polling for order status. For best practices and details, see the Rate limiting guideline.

To check the status of an order, you can poll the Orders API:

1. Use a valid access token and send a GET request to the `/v2/checkout/orders/{id}` endpoint, replacing `{id}` with the order ID from your [Create order](/api/orders/v2#orders-create-response) response.
2. Review the response to determine the current order status and take action as needed.

| Parameter name   | Description                                                          |
| ---------------- | -------------------------------------------------------------------- |
| `id`             | Unique order ID.                                                     |
| `status`         | Current status of the order.                                         |
| `purchase_units` | List of purchase units for the order, including amount and currency. |
| `payer`          | Information about the buyer, including name and payer ID.            |

For the comprehensive list of response parameters, see
[Show order details](/api/orders/v2/orders-get).
