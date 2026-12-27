---
title: "PayPal developer portal · Platforms · 3D Secure for Fastlane"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/fastlane/3d-secure"
raw_files:
  - "paypal-new/platforms/checkout/fastlane/3d-secure-2026-12-26.md"
  - "paypal-new/platforms/checkout/fastlane/3d-secure-2026-07-15.md"
tags: [paypal, fastlane]
---

## Overview

The Platforms guide covers Fastlane cardholder authentication through JavaScript SDK v5 or server-side Orders v2. Merchants check SDK eligibility after receiving the payment token and order amount. If results are missing, they can retry. Orders v2 checks eligibility after token generation and order placement. It allows one 3DS attempt per transaction. If the buyer closes the modal or fails authentication, another verification requires the SDK (lines 20–23, 104–113, 177–181).

Only Orders v2 reports enrollment. Check liability shift before authorization and capture status before fulfillment (lines 168–175, 307–347, 411–423).

**Warning:** The SDK example places attributes outside the opening script tag (lines 83–88). Redirect instructions specify `redirect_url`, but the example uses `redirect_uri` (line 269).

## Changes since July 15, 2026

December adds a JavaScript SDK v5 badge (December lines 5–12, absent from July lines 1–9). The one-attempt Orders v2 limit and SDK retry options remain unchanged (July lines 11–14, December lines 20–23).

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/fastlane/3d-secure-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/fastlane/3d-secure-2026-07-15|July 15, 2026 comparison snapshot]]
