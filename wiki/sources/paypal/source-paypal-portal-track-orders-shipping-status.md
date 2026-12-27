---
title: "PayPal developer portal · Shipping statuses for the Add Tracking API v1"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/track-orders/shipping-status"
raw_files:
  - "paypal-new/track-orders/shipping-status-2026-12-26.md"
  - "paypal-new/track-orders/shipping-status-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

The Add Tracking API v1 guide explains which `status` value to use when adding or updating tracking information. Set the status once when you add or update the tracking number. You don't need to update it for every shipment change (lines 17 and 26).

Lines 21–24 explain all four values. `SHIPPED` is recommended for most items. `DELIVERED` means the item had already arrived when you uploaded the tracking number.

Adding tracking through `/v1/shipping/trackers-batch` is deprecated. PayPal directs new integrations to Orders v2, which does not use shipping statuses when adding tracking. Line 28 links to separate tracker cancellation guidance (lines 15 and 28).

## Changes since July 15, 2026

July lines 9–18 list the four statuses and explain when to update them. December lines 15–28 retain those values, identify them as Add Tracking API v1 guidance, add the batch endpoint deprecation warning and clarify that Orders v2 does not use shipping statuses when adding tracking.

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/track-orders/shipping-status-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/track-orders/shipping-status-2026-07-15|July 15, 2026 comparison snapshot]]
