<!-- Source URL: https://developer.paypal.com/track-orders.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Add package tracking to orders
description: Send shipment tracking numbers to PayPal with the Orders v2 API or
  the Add Tracking API v1 to release held money sooner, reduce dispute costs,
  and keep payers informed.
---

# Add package tracking to orders (/track-orders)



Package tracking tells PayPal where an order is after you ship it. After you ship physical goods, send PayPal the tracking number and carrier for each package.

## Why send tracking information [#why-send-tracking-information]

PayPal uses tracking information to:

* Help resolve item not received disputes.
* Release money held on a transaction sooner.
* Support your seller protection eligibility.
* Update payers in the PayPal app, with push notifications, and by email.

For example, you ship a T-shirt and a pair of shoes in one FedEx package. You send PayPal the FedEx tracking number for the order. The payer can then follow the package in the PayPal app, and PayPal can use the shipment to release money held on the payment.

## What package tracking covers [#what-package-tracking-covers]

Package tracking applies only to physical goods that payers paid for with PayPal. You can add tracking only after PayPal captures the payment.

## Compare the integrations [#compare-the-integrations]

Use the [Orders v2 API](/api/orders-v2/track-orders/integrate/) for all new integrations. The Add Tracking API v1 is a deprecated, legacy integration. Use it only if you already have an integration that doesn't use the Orders v2 API.

|                               | Orders v2 API                                                       | Add Tracking API v1                                                     |
| ----------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Status                        | Recommended                                                         | Deprecated, legacy                                                      |
| Use when                      | You build a new integration or create orders with the Orders v2 API | You maintain an existing integration that doesn't use the Orders v2 API |
| Identifies the payment with   | Order ID and capture ID                                             | Transaction ID                                                          |
| Item details in each package  | Supported                                                           | Not supported                                                           |
| Tracking numbers in each call | 1 tracking number                                                   | Up to 20 transactions                                                   |

## Next steps [#next-steps]

### [Track using Orders v2 API](/api/orders-v2/track-orders/integrate/)

Add tracking numbers and item details to captured orders. Recommended for all new integrations.

### [Track using Add Tracking API v1 (deprecated)](/api/tracking/track-orders/integrate/)

Maintain an existing integration that doesn't use the Orders v2 API.
