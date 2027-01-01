---
title: "PayPal developer portal · Add tracking information with the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/orders-v2/track-orders/use"
raw_files:
  - "paypal-new/api/orders-v2/track-orders/use-2026-12-26.md"
  - "paypal-new/api/orders-v2/track-orders/use-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

The Orders v2 guide shows sellers how to add package tracking so PayPal can update the payer and qualify held funds for early release. The sandbox walkthrough requires seller and payer accounts and an access token (lines 15–24).

After payer approval, capture the order and verify that the capture is `COMPLETED`. After creating the shipping label, submit one `/track` request per package with the capture ID, carrier and tracking number (lines 131–135, 244–251, 290–299, 403).

Save the tracker ID to update payer email notifications, replace all items or cancel the tracker. Cancellation prevents further changes (lines 401–428).

The examples show different amounts and seller protection statuses for the same capture ID. They establish no effect of tracking on either (lines 180–192, 346–356).

## Changes since July 15, 2026

July listed `COMPLETED`, `PARTIALLY_REFUNDED` and `PENDING` for captured orders but elsewhere required a `COMPLETED` order (July lines 13–17, 126). December explicitly requires a `COMPLETED` capture and adds instructions for updating and irreversibly canceling trackers (December lines 135, 244–247, 405–428, 440–441).

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/api/orders-v2/track-orders/use-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/orders-v2/track-orders/use-2026-07-15|July 15, 2026 comparison snapshot]]
