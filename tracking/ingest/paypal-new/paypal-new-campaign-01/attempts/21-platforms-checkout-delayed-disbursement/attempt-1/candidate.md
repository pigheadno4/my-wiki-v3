---
title: "PayPal developer portal · Platforms · Delay disbursement to sellers"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/delayed-disbursement"
raw_files:
  - "paypal-new/platforms/checkout/delayed-disbursement-2026-12-26.md"
  - "paypal-new/platforms/checkout/delayed-disbursement-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

Approved partners can delay seller disbursement for vetting using server-side Orders v2. They need an access token, seller onboarding with `DELAY_FUNDS_DISBURSEMENT` and seller notification about Seller Protection exclusions. Platform fees require `PARTNER_FEE` onboarding (lines 24–35, 145).

Choose `AUTHORIZE` to hold funds or `CAPTURE` for immediate capture after payment. Set `disbursement_mode` to `DELAYED`. The illustrated capture requires an `APPROVED` order. After capture, use `purchase_units/payments/captures/id` as the referenced payout’s `reference_id`. PayPal automatically disburses after 28 days and deducts seller fees (lines 17–22, 144, 272, 362–380).

**Warning** The examples mix live and sandbox hosts (lines 150, 238, 253). The `CREATED` response lacks a capture ID (lines 325–358). The disbursement Node example retrieves order details, and its HTTP 200 description does not establish payout success (lines 383–411).

## Changes since July 15, 2026

December line 362 corrects July line 358’s truncated `urchase_units/payments/captures/id` to `purchase_units/payments/captures/id`. December lines 19–22 make the `AUTHORIZE` and `CAPTURE` intent values explicit while retaining the payment choices and automatic 28-day disbursement described in July lines 13–16.

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/delayed-disbursement-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/delayed-disbursement-2026-07-15|July 15, 2026 comparison snapshot]]
