<!-- Source URL: https://developer.paypal.com/track-orders/shipping-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Shipping statuses for the Add Tracking API v1
description: Find the shipping status values to use in the status field when you
  add or update tracking information with the Add Tracking API v1.
---

# Shipping statuses for the Add Tracking API v1 (/track-orders/shipping-status)



> **Important:** Adding tracking information with the `/v1/shipping/trackers-batch` endpoint is deprecated. For new integrations, use the [Orders v2 API](/api/orders-v2/track-orders/integrate/).

Use these values in the `status` field when you add or update tracking information with the Add Tracking API v1.

| Status      | Description                                                           | Use this status when                                   |
| ----------- | --------------------------------------------------------------------- | ------------------------------------------------------ |
| `CANCELLED` | The shipment was canceled, and the tracking number no longer applies. | You want to mark a tracking number as no longer valid. |
| `DELIVERED` | The item was already delivered when you uploaded the tracking number. | none                                                   |
| `ON_HOLD`   | The item is on hold.                                                  | Customs or another issue is holding the item.          |
| `SHIPPED`   | The item shipped and is on the way.                                   | You ship most items. This is the recommended status.   |

> **Note:** You don't need to update the status each time the shipment changes. Set the status once, when you add or update the tracking number.

The Orders v2 API doesn't use shipping statuses when you add tracking. To cancel an Orders v2 tracker, see [Add tracking information with the Orders v2 API](/api/orders-v2/track-orders/use/).
