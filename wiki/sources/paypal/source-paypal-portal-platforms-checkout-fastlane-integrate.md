---
title: "PayPal developer portal · Platforms · Integrate Fastlane"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/fastlane/integrate"
raw_files:
  - "paypal-new/platforms/checkout/fastlane/integrate-2026-12-26.md"
  - "paypal-new/platforms/checkout/fastlane/integrate-2026-07-15.md"
tags: [paypal, fastlane]
---

## Overview

This Platforms guide covers Fastlane guest checkout with JavaScript SDK v5 on desktop and mobile web. Lines 23–86 list markets. Business account requirements still apply for production (lines 748–757).

- Complete Fastlane setup, upgrade legacy APIs to Orders v2, process cards with PayPal, offer PayPal alongside the initial email field and collect a billing address (lines 88–94).
- Authenticate Fastlane members by one-time password before retrieving saved details. Use guest checkout if authentication fails or is declined (lines 164–216).
- Quick start and flexible integrations send a single-use token to the server for order creation (lines 259–329, 344–447, 519–545). Vaulting without completing a transaction creates no Fastlane profile. Guest sandbox tests also distinguish opt-in from opt-out (lines 608–611, 621–639).

## Changes since July 15, 2026

July listed US-only web availability and separately limited shipping to US merchants (July lines 11–14, 161). December explicitly identifies JavaScript SDK v5, lists multiple desktop and mobile web markets and omits the US-only merchant shipping note (December lines 10–12, 23–86, 218–235).

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/fastlane/integrate-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/fastlane/integrate-2026-07-15|July 15, 2026 comparison snapshot]]
