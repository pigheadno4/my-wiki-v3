<!-- Source URL: https://developer.paypal.com/api/tracking/track-orders/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Add Tracking API v1 overview
description: Learn how the Add Tracking API v1 sends shipment tracking numbers
  to PayPal to release held money, support seller protection, and keep payers
  informed.
---

# Add Tracking API v1 overview (/api/tracking/track-orders/integrate)



> **Important:** Adding tracking information with the `/v1/shipping/trackers-batch` endpoint is deprecated. For new integrations, use the [Orders v2 API](/api/orders-v2/track-orders/integrate/).

The Add Tracking API v1 sends shipment tracking numbers to PayPal for PayPal transactions. Use it if your integration doesn't use the Orders v2 API.

If you sell physical goods, send tracking numbers to PayPal as soon as you ship. PayPal uses them to confirm shipments, investigate fraud, and keep payers informed.

For example, PayPal holds money from a sale because you're a new seller. You send the tracking number for that transaction. PayPal tracks the shipment and releases the money after delivery.

## Access money sooner [#access-money-sooner]

If PayPal holds money from a physical goods sale, the fastest way to access it is to send the tracking number for the held transaction. PayPal tracks the shipment and releases the money after delivery.

PayPal can hold money for any of these reasons:

* You are a new seller.
* You have been inactive for a period of time.
* Your selling pattern changed recently.
* You sell high-risk items.

When PayPal holds money, send proof of shipment so PayPal can resolve the hold sooner.

## Get seller protection [#get-seller-protection]

PayPal uses the tracking number to determine your seller protection eligibility for a transaction.

If a payer files an item not received claim, send the tracking number as early as possible. PayPal uses the number to confirm that the item was delivered to the right destination. If it was, PayPal closes the claim on your behalf.

## Keep payers informed [#keep-payers-informed]

When you send a tracking number to PayPal:

* PayPal updates the tracking details on the **Transaction Details** page.
* PayPal sends the payer an email with the tracking information. To turn the email on or off, set `notify_buyer` in the API call.
* PayPal sends push notifications from the PayPal app with shipping status updates. Payers receive these notifications if they turn on push notifications for the PayPal app in their device settings. Payers can manage notification preferences in the PayPal app.

## What this API covers [#what-this-api-covers]

With the Add Tracking API v1, you can add tracking information for up to 20 transactions in one call. You can also update, cancel, and show tracking information. This API applies to physical goods and identifies each payment by its transaction ID.

## Next steps [#next-steps]

### [Add tracking information with the Add Tracking API v1](/api/tracking/track-orders/use/)

Add, show, update, and cancel tracking information.

### [Shipping statuses for the Add Tracking API v1](/track-orders/shipping-status/)

Find the status value to send with each tracker.
