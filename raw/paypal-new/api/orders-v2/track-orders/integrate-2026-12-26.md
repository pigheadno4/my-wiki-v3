<!-- Source URL: https://developer.paypal.com/api/orders-v2/track-orders/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Package tracking with the Orders v2 API
description: Learn how the Orders v2 API connects tracking numbers and item
  details to captured orders to reduce dispute costs, release held money sooner,
  and keep payers informed.
---

# Package tracking with the Orders v2 API (/api/orders-v2/track-orders/integrate)



With the Orders v2 API, you connect a shipment to a captured order. After you ship items, call the API to send PayPal the tracking number, the carrier, and optionally the items in each package.

For example, a payer orders a jacket and a pair of boots, and you ship them in two packages. You add one tracker for each package, with the tracking number and the item in that package. The payer sees the status of each package in the PayPal app and can dispute one item instead of the entire order.

## Why send tracking information [#why-send-tracking-information]

If you sell physical goods, send tracking information to PayPal as soon as you ship. Tracking information and item details help you:

* Get money sooner. Adding tracking to an order qualifies money in payment and dispute holds for early release.
* Lower reserve requirements. PayPal builds seller risk profiles from shipping and order status.
* Reduce dispute costs. Payers can dispute individual items instead of the entire order.
* Reduce the need for third-party tracking apps. Payers get real-time package tracking updates in the PayPal app and through push notifications.

Tracking information also helps resolve item not received and significantly not as described disputes. You don't need to call the Disputes API or use the Resolution Center to respond to each dispute.

## How tracking works with an order [#how-tracking-works-with-an-order]

A tracker links one tracking number and carrier to a captured payment on an order. The process has three stages:

1. You create an order that includes item details.
2. The payer approves the order, and you capture the payment.
3. You add a tracker to the order for each package you ship.

If you ship an order in several packages, add one tracker for each package. If you send the same capture ID and tracking number again, PayPal doesn't create a duplicate tracker.

## What this integration covers [#what-this-integration-covers]

You can add tracking only to captured orders. The Orders v2 API covers physical goods that payers paid for with PayPal.

If you have a legacy integration that doesn't use the Orders v2 API, see [Add Tracking API v1 overview](/api/tracking/track-orders/integrate/).

## Keep payers informed [#keep-payers-informed]

When you provide a tracking number, PayPal sends push notifications from the PayPal app with shipping status updates. Payers receive these notifications if they turn on push notifications for the PayPal app in their device settings. Payers can manage notification preferences in the PayPal app.

PayPal can also email the payer the tracking information. To turn the email on, set `notify_payer` to `true` in the API call.

## Next steps [#next-steps]

### [Add tracking information with the Orders v2 API](/api/orders-v2/track-orders/use/)

Create an order, capture it, and add a tracking number.

### [Add tracking information to an order](/api/orders/v2/orders-track-create)

See every field for the Orders v2 API tracking request, including supported carriers.
