---
title: "PayPal developer portal · Add package tracking to orders"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/track-orders"
raw_files:
  - "paypal-new/track-orders-2026-12-26.md"
  - "paypal-new/track-orders-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

After shipping physical goods paid for with PayPal, sellers can send PayPal each package’s tracking number and carrier only after PayPal captures the payment. Tracking helps PayPal resolve item not received disputes, release held funds sooner, support seller protection eligibility and update payers (lines 16–31).

Use Orders v2 for all new integrations and orders created with Orders v2. Reserve the deprecated Add Tracking API v1 for existing integrations that don’t use Orders v2. The comparison table (lines 37–43) lists order and capture IDs, package item details and one tracking number per call for Orders v2. V1 uses a transaction ID, lacks package item details and supports up to 20 transactions per call.

## Changes since July 15, 2026

July lines 9–12 routed sellers by checkout integration. December lines 16 and 31 specify shipment, physical goods paid for with PayPal and payment capture, while December lines 35–43 recommend Orders v2 for all new integrations, identify v1 as deprecated and compare identifiers, item details and per-call limits.

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/track-orders-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/track-orders-2026-07-15|July 15, 2026 comparison snapshot]]
