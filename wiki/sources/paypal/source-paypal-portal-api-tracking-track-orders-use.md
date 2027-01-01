---
title: "PayPal developer portal · Add tracking information with the Add Tracking API v1"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/tracking/track-orders/use"
raw_files:
  - "paypal-new/api/tracking/track-orders/use-2026-12-26.md"
  - "paypal-new/api/tracking/track-orders/use-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

PayPal deprecates adding tracking information through `/v1/shipping/trackers-batch` and directs new integrations to Orders v2. The v1 sandbox guide requires seller and payer accounts, an access token and a completed PayPal transaction ID (lines 15–27).

- Sellers can add tracking for up to 20 transactions per call. Include a tracking number and carrier for physical goods. For tracking without a number, omit both fields (lines 31, 60–66, 115).
- HTTP `200 OK` can include rejections. Check `tracker_identifiers` and `errors`, and save each added tracker’s `self` link (lines 108–111).
- Retrieve trackers with `GET`. Send the full tracker by `PUT` for up to five updates per tracker. Set `status` to `CANCELLED` to cancel tracking (lines 133, 171, 192).

## Changes since July 15, 2026

December adds the batch-add deprecation warning and Orders v2 recommendation (December line 15), absent from the July introduction (July lines 5–24). July showed mixed batch results and described sending the information to change (July lines 68–130, 237), while December explicitly explains both response arrays and specifies a full tracker body and five-update limit (December lines 108–111, 171).

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/api/tracking/track-orders/use-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/tracking/track-orders/use-2026-07-15|July 15, 2026 comparison snapshot]]
