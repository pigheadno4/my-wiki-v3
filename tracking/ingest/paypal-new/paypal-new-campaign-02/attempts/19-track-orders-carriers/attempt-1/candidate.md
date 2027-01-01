---
title: "PayPal developer portal · Carriers for the Add Tracking API v1"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/track-orders/carriers"
raw_files:
  - "paypal-new/track-orders/carriers-2026-12-26.md"
  - "paypal-new/track-orders/carriers-2026-07-15.md"
tags: [paypal, order-tracking]
---

## Overview

Developers use this reference to select the `carrier` value when adding, updating or canceling tracking information with the Add Tracking API v1. The values apply only to v1. PayPal directs Orders v2 users to a separate order tracking reference (line 15).

Choose the carrier’s country-specific version when available, otherwise use its global version. For an unlisted carrier, set `carrier` to `OTHER` and supply its name in `carrier_name_other` (lines 17–19).

The note references two-character ISO country codes (line 21), while the tables show `GLOBAL` (lines 25–545) or three-letter country labels such as `ARG` and `AUS` (lines 553–594).

## Changes since July 15, 2026

July lines 9–15 described carrier selection without an explicit v1-only restriction. December lines 15–19 explicitly limit the values to Add Tracking API v1 and direct Orders v2 users to a separate reference while retaining the global and unlisted-carrier fallback instructions.

## Related

- Company [[paypal]]
- Topic [[paypal-order-tracking]]

## Raw Sources

- [[raw/paypal-new/track-orders/carriers-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/track-orders/carriers-2026-07-15|July 15, 2026 comparison snapshot]]
