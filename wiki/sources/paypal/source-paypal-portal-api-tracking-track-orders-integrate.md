---
title: "PayPal developer portal · Add Tracking API v1 overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/tracking/track-orders/integrate"
raw_files:
  - "paypal-new/api/tracking/track-orders/integrate-2026-12-26.md"
  - "paypal-new/api/tracking/track-orders/integrate-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

Sellers whose integrations do not use Orders v2 can use Add Tracking API v1 to send PayPal shipment tracking numbers for physical goods when they ship. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. PayPal directs new integrations to Orders v2 (lines 16–20).

V1 identifies payments by transaction ID, supports adding tracking for up to 20 transactions per call and lets sellers show, update or cancel tracking information (line 53).

PayPal describes releasing held funds after delivery (line 26). It uses tracking to assess seller protection eligibility. This v1 guide describes PayPal closing an item not received claim when it confirms delivery to the correct destination (lines 39–41). For external disputes the issuer or card network decides the outcome. See [[source-paypal-portal-api-disputes]]. Lines 47–49 cover transaction details, `notify_buyer` email control and payer push notification settings.

## Changes since July 15, 2026

July describes merchant shipment tracking for tangible goods without naming an API version (July lines 9–11). December identifies v1 for integrations outside Orders v2, documents the deprecation of adding tracking through the batch endpoint, directs new integrations to Orders v2 and specifies the 20-transaction limit per add call (December lines 16–20 and 53).

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/api/tracking/track-orders/integrate-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/tracking/track-orders/integrate-2026-07-15|July 15, 2026 comparison snapshot]]
