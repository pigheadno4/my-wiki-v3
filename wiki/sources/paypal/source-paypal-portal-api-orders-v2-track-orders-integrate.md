---
title: "PayPal developer portal · Package tracking with the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/orders-v2/track-orders/integrate"
raw_files:
  - "paypal-new/api/orders-v2/track-orders/integrate-2026-12-26.md"
  - "paypal-new/api/orders-v2/track-orders/integrate-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

Sellers use the Orders v2 API to link shipments to captured orders for physical goods paid for with PayPal. After the payer approves the order and the seller captures payment, the seller adds one tracker per shipped package with its tracking number, carrier and optional item details (lines 16, 33–39, 43). Resubmitting the same capture ID and tracking number does not create a duplicate tracker (line 39).

Payers receive shipping push notifications if they enable them for the PayPal app in device settings. Sellers can enable tracking emails with `notify_payer` set to `true` (lines 49–51). The guide directs legacy integrations that do not use Orders v2 to the Add Tracking API v1 overview (line 45).

## Changes since July 15, 2026

July lines 9–18 describe tracking benefits for tangible goods. December lines 33–45 explicitly limit Orders v2 tracking to captured orders for physical goods paid for with PayPal, explain per-package tracking and duplicate handling, and direct legacy integrations that do not use Orders v2 to the v1 overview.

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/api/orders-v2/track-orders/integrate-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/orders-v2/track-orders/integrate-2026-07-15|July 15, 2026 comparison snapshot]]
